"""LensLibrary/Smith1992a: two meniscus lenses around a stop, f/20, 134 deg. RayOptics 0.9.12.

Rays are aimed at the paraxial stop size on the real stop. The package only has an approximate
model of BK1, so the indices of lens.md are used.
"""

import json
import math

import numpy as np
from opticalglass.opticalmedium import InterpolatedMedium
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTHS = (486.1327, 587.5618, 656.2725)
BK1 = (InterpolatedMedium("BK1", pairs=list(zip(WAVELENGTHS, (1.5156636, 1.510091, 1.5076263)))),)
FNO = 20.0
ANGLES = (0.0, 33.5, 67.0)
STOP = 3
START = 200.0  # length of the rays in front of the entrance pupil

ROWS = [  # radius (0 is flat), thickness, material
    (8.57, 2.2, BK1),
    (8.63, 6.9, None),
    (0.0, 6.9, None),  # stop
    (-8.63, 2.2, BK1),
    (-8.57, 92.92476078, None),
]


def build(epd):
    opm = OpticalModel()
    opm.radius_mode = True
    sm, osp = opm["seq_model"], opm["optical_spec"]
    osp["pupil"] = PupilSpec(osp, key=["object", "epd"], value=epd)
    osp["fov"] = FieldSpec(osp, key=["object", "angle"], value=1.0, flds=[0.0, 1.0])
    osp["wvls"] = WvlSpec([(w, 1.0) for w in WAVELENGTHS], ref_wl=1)
    sm.do_apertures = False
    sm.gaps[0].thi = 1e10
    for i, (radius, thickness, material) in enumerate(ROWS, start=1):
        sm.add_surface([radius, thickness, *(material or ())])
        if i == STOP:
            sm.set_stop()
    opm.update_model()
    return opm


focal = build(1.0)["analysis_results"]["parax_data"].fod.efl
opm = build(abs(focal) / FNO)
sm = opm["seq_model"]
parax = opm["analysis_results"]["parax_data"]
data = parax.fod
stop_radius = abs(parax.ax_ray[STOP][0])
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
        uv -= delta * min(1.0, 1.0 / np.linalg.norm(delta))
    return None


largest = 0.0
for wavelength in WAVELENGTHS:
    chiefs, previous = {}, np.zeros(2)
    for angle in np.linspace(0.0, 67.0, 135):  # follow the chief ray out to the edge
        previous = aim(float(angle), np.zeros(2), previous, wavelength)
        chiefs[float(angle)] = previous
    for angle in ANGLES:
        for t in (math.pi / 2, -math.pi / 2):  # top and bottom edge rays
            uv = chiefs[angle]
            for r in np.linspace(0.1, 1.0, 10):
                target = r * stop_radius * np.array([math.cos(t), math.sin(t)])
                found = aim(angle, target, uv, wavelength)
                if found is None:
                    continue
                uv = found
                point = shoot(angle, uv, wavelength)[-1][0]
            largest = max(largest, math.hypot(point[0], point[1]))

print(json.dumps({"zemax_f": float(abs(focal)), "zemax_bf": float(data.bfl), "zemax_ih": float(largest)}))
