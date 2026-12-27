"""LensLibrary/Dyson1959: unit-magnification relay, one thick lens and a concave mirror. RayOptics 0.9.12."""

import json
import math

import numpy as np
from opticalglass.opticalmedium import ConstantIndex
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

NM = 253.0
F_SILICA = ConstantIndex(1.50585, "F_SILICA")
FNO = 0.5
OBJECT = 35.9

ROWS = [  # radius, thickness, medium after
    (-35.92906, 64.1, None),
    (-100.0, -64.1, "REFL"),  # stop
    (-35.92906, -35.91951355, F_SILICA),
]

opm = OpticalModel()
opm.radius_mode = True
sm, osp = opm["seq_model"], opm["optical_spec"]
osp["pupil"] = PupilSpec(osp, key=["object", "epd"], value=1.0)
osp["fov"] = FieldSpec(osp, key=["object", "height"], value=4.0, flds=[0.0, 2.0, 4.0])
osp["wvls"] = WvlSpec([(NM, 1.0)], ref_wl=0)
sm.do_apertures = False
sm.gaps[0].thi = OBJECT
for i, (radius, thickness, medium) in enumerate(ROWS, start=1):
    sm.add_surface([radius, thickness, *([medium] if medium else [])])
    if i == 2:
        sm.set_stop()
sm.gaps[0].medium = F_SILICA
opm.update_model()
data = opm["analysis_results"]["parax_data"].fod

epd = abs(data.efl) / FNO
distance = OBJECT + data.enp_dist  # object to entrance pupil


def landing(height, px, py):
    """Distance from the image center of the ray through (px, py) of the pupil."""
    direction = np.array([px * epd / 2, py * epd / 2 - height, distance])
    direction *= math.copysign(1.0, distance) / np.linalg.norm(direction)
    try:
        ray, _, _ = trace.trace(sm, np.array([0.0, height, 0.0]), direction, NM)
    except TraceError:
        return 0.0
    return math.hypot(ray[-1][0][0], ray[-1][0][1])


largest = max(
    landing(h, r * math.cos(t), r * math.sin(t))
    for h in (0.0, 2.0, 4.0)
    for r in np.linspace(0, 1, 41)
    for t in np.linspace(0, 2 * math.pi, 145)
)
print(json.dumps({"zemax_mag": float(abs(data.m)), "zemax_ih": float(largest)}))
