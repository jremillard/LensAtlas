"""LensLibrary/Miyamoto1964: fisheye lens of 180 deg, f = 8 mm. RayOptics 0.9.12.

Rays are aimed at the stop. Its size is that of the real edge ray of the axial beam.
"""

import json
import math

import numpy as np
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

D_NM = 587.5618
EPD = 2.0
ANGLES = (0.0, 60.0, 90.0)
STOP = 10
START = 200.0  # length of the rays in front of the entrance pupil

BK7, FK = (1.5168, 64.2), (1.4883, 70.4)
ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (47.91, 2.8, BK7),
    (18.85, 15.2, None),
    (48.4, 2.4, FK),
    (8.88, 9.6, None),
    (-36.16, 0.8, FK),
    (10.21, 3.6, (1.7865, 26.0)),
    (37.0, 2.0, None),
    (0.0, 1.2, (1.5174, 59.0)),
    (0.0, 3.0, None),
    (0.0, 1.0, None),  # stop
    (3078.0, 0.8, (1.7865, 26.0)),
    (7.6, 8.8, (1.7445, 45.0)),
    (-13.0, 10.4, None),
    (110.0, 1.6, (1.7865, 26.0)),
    (14.17, 12.0, (1.7023, 41.0)),
    (-32.0, 1.5, (1.6686, 41.9)),
    (-26.98, 12.07646356, None),
]

opm = OpticalModel()
opm.radius_mode = True
sm, osp = opm["seq_model"], opm["optical_spec"]
osp["pupil"] = PupilSpec(osp, key=["object", "epd"], value=EPD)
osp["fov"] = FieldSpec(osp, key=["object", "angle"], value=1.0, flds=[0.0, 1.0])
osp["wvls"] = WvlSpec([(D_NM, 1.0)], ref_wl=0)
sm.do_apertures = False
sm.gaps[0].thi = 1e10
for i, (radius, thickness, glass) in enumerate(ROWS, start=1):
    sm.add_surface([radius, thickness, *(glass or ())])
    if i == STOP:
        sm.set_stop()
opm.update_model()
parax = opm["analysis_results"]["parax_data"]
data = parax.fod
sm.gaps[0].thi = 10.0
opm.update_model()
pupil_z = 10.0 + data.enp_dist


def shoot(angle, uv):
    """Ray through the point ``uv`` of a plane normal to it at the paraxial entrance pupil."""
    a = math.radians(angle)
    direction = np.array([0.0, math.sin(a), math.cos(a)])
    across = np.array([0.0, math.cos(a), -math.sin(a)])
    start = np.array([uv[0], 0.0, pupil_z]) + uv[1] * across - START * direction
    return trace.trace(sm, start, direction, D_NM, intersect_obj=False)[0]


stop_radius = shoot(0.0, (0.0, 1.0))[STOP][0][1]  # pupil diameter 2


def aim(angle, target, guess):
    """Newton iteration for the ray that meets the stop at ``target``. None if it fails."""
    uv = np.array(guess, dtype=float)
    for _ in range(40):
        try:
            miss = shoot(angle, uv)[STOP][0][:2] - target
            if np.linalg.norm(miss) < 1e-9:
                return uv
            jacobian = np.array([
                (shoot(angle, uv + step)[STOP][0][:2] - target - miss) / 1e-6
                for step in np.eye(2) * 1e-6
            ]).T  # fmt: skip
        except TraceError:
            return None
        delta = np.linalg.solve(jacobian, miss)
        uv -= delta * min(1.0, 2.0 / np.linalg.norm(delta))
    return None


chiefs, previous = {}, np.zeros(2)
for angle in np.arange(0.0, 90.5, 2.0):  # follow the chief ray out to the edge
    previous = aim(angle, np.zeros(2), previous)
    chiefs[float(angle)] = previous

largest = 0.0
for angle in ANGLES:
    for t in (math.pi / 2, -math.pi / 2):  # top and bottom edge rays
        uv = chiefs[angle]
        for r in np.linspace(0.1, 1.0, 10):
            found = aim(angle, r * stop_radius * np.array([math.cos(t), math.sin(t)]), uv)
            if found is None:
                continue
            uv = found
            point = shoot(angle, uv)[-1][0]
        largest = max(largest, math.hypot(point[0], point[1]))

print(
    json.dumps(
        {"zemax_f": float(abs(data.efl)), "zemax_bf": float(data.bfl), "zemax_ih": float(largest)}
    )
)
