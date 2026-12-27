"""LensLibrary/Liang2002b: finite-conjugate micro-objective with conics, NA 0.4. RayOptics 0.9.12.

The package has no PMMA and only an approximate BK7, so the indices of lens.md are used.
"""

import json
import math

import numpy as np
from opticalglass.opticalmedium import ConstantIndex
from rayoptics.elem.profiles import Conic
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

NM = 640.0
BK7 = ConstantIndex(1.5148462, "BK7")
PMMA = 1.4897314
NA = 0.4
HEIGHTS = (0.0, 0.0625, 0.125)
OBJECT = 0.17
STOP = 5

ROWS = [  # radius (0 is flat), thickness, index, conic constant
    (0.0, 0.15, None),
    (0.0, 1.0, PMMA),
    (-1.019295, 0.15, None, 0.5844),
    (1.152679, 2.0, PMMA, -1.933),
    (0.0, 0.5, None),  # stop
    (1.632929, 2.0, PMMA, -3.984),
    (0.0, 3.610551, None),
]

opm = OpticalModel()
opm.radius_mode = True
sm, osp = opm["seq_model"], opm["optical_spec"]
osp["pupil"] = PupilSpec(osp, key=["object", "epd"], value=0.1)
osp["fov"] = FieldSpec(osp, key=["object", "height"], value=max(HEIGHTS), flds=list(HEIGHTS))
osp["wvls"] = WvlSpec([(NM, 1.0)], ref_wl=0)
sm.do_apertures = False
sm.gaps[0].thi = OBJECT
for i, (radius, thickness, index, *conic) in enumerate(ROWS, start=1):
    sm.add_surface([radius, thickness, *([index] if index else [])])
    if conic:
        sm.ifcs[i].profile = Conic(r=radius, cc=conic[0])
    if i == STOP:
        sm.set_stop()
sm.gaps[0].medium = BK7
opm.update_model()
data = opm["analysis_results"]["parax_data"].fod

distance = OBJECT + data.enp_dist  # object to entrance pupil
edge = abs(distance) * math.tan(math.asin(NA / BK7.rindex(NM)))


def landing(height, px, py):
    direction = np.array([px * edge, py * edge - height, distance])
    direction *= math.copysign(1.0, distance) / np.linalg.norm(direction)
    try:
        ray, _, _ = trace.trace(sm, np.array([0.0, height, 0.0]), direction, NM)
    except TraceError:
        return 0.0
    return math.hypot(ray[-1][0][0], ray[-1][0][1])


largest = max(
    landing(h, r * math.cos(t), r * math.sin(t))
    for h in HEIGHTS
    for r in np.linspace(0, 1, 41)
    for t in np.linspace(0, 2 * math.pi, 145)
)
print(json.dumps({
    "zemax_f": float(abs(data.efl)),
    "zemax_bf": float(data.bfl),
    "zemax_mag": float(abs(data.m)),
    "zemax_ih": float(largest),
}))
