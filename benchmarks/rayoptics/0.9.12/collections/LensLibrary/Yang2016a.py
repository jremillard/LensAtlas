"""LensLibrary/Yang2016a: fisheye lens of 180 deg, f = 16 mm, f/2.84. RayOptics 0.9.12.

Rays are aimed at the paraxial stop size on the real stop.
"""

import json
import math

import numpy as np
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTHS = (486.1327, 587.5618, 656.2725)
D_NM = WAVELENGTHS[1]
F_NUMBER = 2.84
ANGLES = (0.0, 30.0, 60.0, 90.0)
STEP = 2.5  # deg, from field to field
STOP = 11
START = 200.0  # length of the rays in front of the entrance pupil

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (81.0, 5.0, None),
    (76.461, 3.0, (1.6968, 55.4)),
    (20.615, 16.324, None),
    (-144.269, 2.5, (1.6968, 55.4)),
    (19.579, 10.993, None),
    (168.743, 4.0, (1.51112, 60.4)),
    (-118.106, 0.0, None),
    (26.797, 4.0, (1.5168, 64.2)),
    (35.702, 5.0, (1.64769, 33.8)),
    (-198.347, 15.645, None),
    (0.0, 3.575, None),  # stop
    (83.789, 4.715, (1.497, 81.6)),
    (-13.597, 1.5, (1.80518, 25.4)),
    (-30.051, 0.0, None),
    (123.727, 4.0, (1.5168, 64.2)),
    (-52.823, 38.25244528, None),
]

opm = OpticalModel()
opm.radius_mode = True
sm, osp = opm["seq_model"], opm["optical_spec"]
osp["pupil"] = PupilSpec(osp, key=["object", "epd"], value=1.0)
osp["fov"] = FieldSpec(osp, key=["object", "angle"], value=1.0, flds=[0.0, 1.0])
osp["wvls"] = WvlSpec([(w, 1.0) for w in WAVELENGTHS], ref_wl=1)
sm.do_apertures = False
sm.gaps[0].thi = 1e10
for i, (radius, thickness, glass) in enumerate(ROWS, start=1):
    sm.add_surface([radius, thickness, *(glass or ())])
    if i == STOP:
        sm.set_stop()
opm.update_model()
parax = opm["analysis_results"]["parax_data"]
data = parax.fod
# the paraxial ray belongs to a pupil diameter of 1
stop_radius = abs(parax.ax_ray[STOP][0]) * data.efl / F_NUMBER
sm.gaps[0].thi = 10.0
opm.update_model()
pupil_z = 10.0 + data.enp_dist


def shoot(angle, uv, wavelength):
    """Ray through the point ``uv`` of a plane normal to it at the paraxial entrance pupil."""
    a = math.radians(angle)
    direction = np.array([0.0, math.sin(a), math.cos(a)])
    across = np.array([0.0, math.cos(a), -math.sin(a)])
    start = np.array([uv[0], 0.0, pupil_z]) + uv[1] * across - START * direction
    return trace.trace(sm, start, direction, wavelength, intersect_obj=False)[0]


def aim(angle, target, guess, wavelength):
    """Newton iteration for the ray that meets the stop at ``target``. None if it fails."""
    uv = np.array(guess, dtype=float)
    for _ in range(40):
        try:
            miss = shoot(angle, uv, wavelength)[STOP][0][:2] - target
            if np.linalg.norm(miss) < 1e-9:
                return uv
            jacobian = np.array([
                (shoot(angle, uv + step, wavelength)[STOP][0][:2] - target - miss) / 1e-6
                for step in np.eye(2) * 1e-6
            ]).T  # fmt: skip
        except TraceError:
            return None
        delta = np.linalg.solve(jacobian, miss)
        uv -= delta * min(1.0, 2.0 / np.linalg.norm(delta))
    return None


chiefs = {}
for wavelength in WAVELENGTHS:
    uv = np.zeros(2)
    for angle in np.arange(0.0, 90.0 + STEP / 2, STEP):  # follow the chief ray out to the edge
        uv = aim(angle, np.zeros(2), uv, wavelength)
        chiefs[float(angle), wavelength] = uv

heights = {key: shoot(key[0], uv, key[1])[-1][0][1] for key, uv in chiefs.items()}
lateral = max(np.ptp([heights[angle, w] for w in WAVELENGTHS]) for angle in ANGLES)

largest = 0.0
for angle in ANGLES:
    for wavelength in WAVELENGTHS:
        for edge in (stop_radius, -stop_radius):  # top and bottom edge rays
            uv = chiefs[angle, wavelength]
            for r in np.linspace(0.05, 1.0, 20):
                uv = aim(angle, np.array([0.0, r * edge]), uv, wavelength)
                if uv is None:
                    break  # the ray is lost
            if uv is not None:
                point = shoot(angle, uv, wavelength)[-1][0]
                largest = max(largest, math.hypot(point[0], point[1]))

out = {
    "f": float(data.efl),
    "bf": float(data.bfl),
    "ih": float(abs(heights[90.0, D_NM])),
    "lateral": float(1000 * lateral),
    "zemax_f": float(abs(data.efl)),
    "zemax_bf": float(data.bfl),
    "zemax_ih": float(largest),
}
print(json.dumps(out))
