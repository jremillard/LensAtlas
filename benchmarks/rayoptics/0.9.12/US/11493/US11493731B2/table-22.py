"""Miniature camera lens, 6 elements, 4.28 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 0.21  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16
    1: (0.0296, -0.0020817, 0.0039568, -0.0027906, 0.00087845, 0.00072506, 0.00014175, 0.00025376),
    2: (10.0, 0.086133, -0.29341, 1.1347, -2.6961, 3.7818, -2.8374, 0.89009),
    4: (1.2074, 0.0029707, -0.30769, 0.89952, 5.0008, -35.433, 78.993, -61.121),
    6: (-1.1628, -0.047928, 0.38356, -1.0269, -2.9588, 27.779, -65.934, 53.873),
    7: (2.7368, -0.031558, 0.030829, 0.47907, -1.1657, 0.17497, 2.2863, -2.1273),
    8: (1.2347, -0.1141, 0.12401, 0.11928, -0.82838, 1.3867, -0.87222, 0.17502),
    9: (56.2185, -0.077965, -0.015973, 0.048852, -0.035578, -0.025461, 0.048139, 0.004066),
    10: (1.2527, -0.090989, 0.025896, -0.0038605, 0.0033027, -0.0059476, -0.0015079, 0.0025546),
    11: (-0.7618, -0.030412, 0.026098, 0.0014862, -0.00060006, -0.00030753, -3.0425e-05, 2.2202e-05),
    12: (-2.8585, 0.0006796, 0.0008444, 5.6544e-05, -3.9863e-06, -1.0622e-06, -5.5047e-08, 1.9926e-08),
    13: (-10.0001, -0.028057, 0.0023245, -0.0001422, -2.4462e-05, -1.2287e-07, 1.2816e-07, 3.6232e-08),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (1.6404, 0.6263, 1.55),  # 1
    (10.8411, 0.0465, None),
    (3.6885, 0.2049, 1.67),
    (1.7451, 0.1528, None),
    (0.0, 0.0469, None),  # 5
    (-5.6892, 0.3461, 1.55),
    (-2.4523, 0.0499, None),
    (-24.0099, 0.3465, 1.67),
    (-8.3378, 1.0024, None),
    (-2.1669, 0.3065, 1.65),  # 10
    (-1.7584, 0.7042, None),
    (-2.6277, 0.2478, 1.54),
    (7.0732, 0.3538, None),
    (0.0, 0.11, 1.52),
    (0.0, 0.3531, None),  # 15
]


def build(table, distance=1e10):
    opm = OpticalModel()
    opm.radius_mode = True
    sm, osp = opm["seq_model"], opm["optical_spec"]
    osp["pupil"] = PupilSpec(osp, key=["object", "epd"], value=EPD)
    osp["fov"] = FieldSpec(osp, key=["object", "angle"], value=1.0, flds=[0.0, 1.0])
    osp["wvls"] = WvlSpec([(WAVELENGTH, 1.0)], ref_wl=0)
    sm.do_apertures = False
    sm.gaps[0].thi = distance
    for i, (radius, thickness, index) in enumerate(table, start=1):
        sm.add_surface([radius, thickness, index] if index else [radius, thickness])
        if i == min(STOP, len(table)):
            sm.set_stop()
        if i in ASPHERES:
            conic, *terms = ASPHERES[i]
            sm.ifcs[sm.cur_surface].profile = EvenPolynomial(
                r=radius,
                cc=conic,
                coefs=[0.0, *terms],  # starts with r^2
            )
    opm.update_model()
    return opm


def focal_length(opm):
    """1 / power, also if the last medium is not air."""
    return float(opm["analysis_results"]["parax_data"].fod.fl_obj)


out = {}
lens = build(ROWS)
out["f"] = focal_length(lens)
print(json.dumps(out))
