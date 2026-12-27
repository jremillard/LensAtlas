"""US4265510A/system-30: off-axis three-mirror telescope. RayOptics 0.9.12.

RayOptics turns z towards +y for a positive alpha, the lens data towards -y, so the tilts about x
change their sign. The stop is the first surface: rays start on a plane in front of it.
"""

import json
import math

import numpy as np
from rayoptics.elem.profiles import Conic
from rayoptics.elem.surface import DecenterData
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace

WVL = 10000.0
EPD = 32.4
START = 10.0
FIELDS = [(0, -2.5), (0, -2.25), (0, -2.75), (5, -2.5), (5, -2.25), (5, -2.75)]

# ("s", radius (0 is flat), thickness, mirror conic) or ("cb", decenter y, tilt x, thickness)
ROWS = [
    ("s", 0.0, 80.19, None),  # 1, stop
    ("cb", 31.6, 0.0, 0.0),
    ("s", -112.58, 0.0, -0.7762),  # 3
    ("cb", 0.0, 0.0, 0.0),
    ("cb", -31.6, 0.0, -49.222),
    ("cb", 32.297, -2.2521, 0.0),
    ("s", -33.574, 0.0, -3.4876),  # 7
    ("cb", 0.0, 2.2521, 0.0),
    ("cb", -32.297, 0.0, 58.603),
    ("cb", 33.537, -2.0983, 0.0),
    ("s", -46.402, 0.0, -0.18303),  # 11
    ("cb", 0.0, 2.0983, 0.0),
    ("cb", -33.537, 0.0, -46.703),
    ("cb", 31.6, 0.0, 0.0),
    ("s", 0.0, 0.0, None),  # 15
    ("cb", 0.0, 0.0, 0.0),
    ("cb", -31.6, 0.0, 0.0),
]

opm = OpticalModel()
opm.radius_mode = True
sm, osp = opm["seq_model"], opm["optical_spec"]
osp["pupil"] = PupilSpec(osp, key=["object", "epd"], value=EPD)
osp["fov"] = FieldSpec(osp, key=["object", "angle"], value=1.0, flds=[0.0])
osp["wvls"] = WvlSpec([(WVL, 1.0)], ref_wl=0)
sm.do_apertures = False
sm.gaps[0].thi = START
for i, row in enumerate(ROWS):
    if row[0] == "cb":
        _, y, tilt, thickness = row
        # A coordinate break is a flat surface in air that carries the decenter.
        sm.add_surface([0.0, thickness])
        sm.ifcs[sm.cur_surface].decenter = DecenterData("decenter", y=y, alpha=-tilt)
        continue
    _, radius, thickness, conic = row
    sm.add_surface([radius, thickness, *(["REFL"] if conic is not None else [])])
    if conic is not None:
        sm.ifcs[sm.cur_surface].profile = Conic(r=radius, cc=conic)
    if i == 0:
        sm.set_stop()
opm.update_model()

TAN_X = 1e-4


def chief_x(tan_x):
    """Image position in x of the ray through the center of the stop, y field -2.5 deg."""
    d = np.array([tan_x, math.tan(math.radians(-2.5)), 1.0])
    start = -START * d
    start[2] = 0.0
    return trace.trace(sm, start, d / np.linalg.norm(d), WVL)[0][-1][0][0]


focal = abs(chief_x(TAN_X) - chief_x(-TAN_X)) / (2 * TAN_X)


def spot_diameter(field, count=41):
    """Diameter of the circle about the centroid with 80% of the rays."""
    d = np.array([math.tan(math.radians(field[0])), math.tan(math.radians(field[1])), 1.0])
    d /= np.linalg.norm(d)
    grid = np.linspace(-1, 1, count)
    points = []
    for px in grid:
        for py in grid:
            if math.hypot(px, py) <= 1:
                start = np.array([px * EPD / 2, py * EPD / 2, START]) - d * START / d[2]
                start[2] = 0.0
                ray, _, _ = trace.trace(sm, start, d, WVL)
                points.append(ray[-1][0][:2])
    points = np.array(points)
    return 2 * np.quantile(np.linalg.norm(points - points.mean(axis=0), axis=1), 0.8)


print(json.dumps({
    "f": float(focal),
    "d80": float(max(spot_diameter(f) for f in FIELDS) / focal * 1e6),
}))
