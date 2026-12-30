"""Wide-angle lens, 6 elements, 4.12 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 0.21  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    2: (0.0, -0.033462, 0.018801, -0.056519, 0.095002, -0.10701, 0.07889, -0.036577, 0.0097179, -0.001126),
    3: (0.0, -0.049719, 0.0089107, -0.030018, 0.073345, -0.10423, 0.090024, -0.045927, 0.012859, -0.0015239),
    4: (7.1467, -0.036044, 0.003432, 0.0079922, -0.03114, 0.050959, -0.042154, 0.019103, -0.0044761, 0.00042209),
    5: (0.0, 0.098377, -0.26415, 0.35723, -0.32349, 0.19812, -0.080408, 0.020423, -0.0028709, 0.00015995),
    6: (-9.9491, 0.043292, -0.13124, 0.10347, -0.040879, -0.0012434, 0.00889, -0.0039117, 0.00076702, -6.0371e-05),
    7: (0.0, -0.069123, 0.093023, -0.14961, 0.14398, -0.087577, 0.033902, -0.0080726, 0.0010647, -5.5638e-05),
    8: (-6.8993, -0.053468, 0.024483, 1.5944e-05, -0.014602, 0.013507, -0.0063137, 0.0016573, -0.00022903, 1.287e-05),
    9: (0.0, -0.03977, -0.037795, 0.083372, -0.057824, -0.05226, 0.15684, -0.1715, 0.11331, -0.049762),
    10: (0.0, 0.052711, 0.0080795, -0.20125, 0.52979, -0.81071, 0.83505, -0.60738, 0.31787, -0.12005),
    11: (-0.9845, -0.040234, 0.1505, -0.24212, 0.266, -0.21316, 0.12613, -0.054908, 0.01747, -0.00402),
    12: (-1.0, -0.1521, 0.12734, -0.11307, 0.078543, -0.041253, 0.016433, -0.0049644, 0.0011289, -0.00019047),
    13: (-1.0, -0.22237, 0.14076, -0.080843, 0.036084, -0.012017, 0.0029642, -0.00054191, 7.3363e-05, -7.309e-06),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, -0.1486, None),  # 1
    (3.5333, 0.3149, 1.62),
    (4.4769, 0.2096, None),
    (8.1514, 0.8665, 1.55),
    (-3.7193, 0.03, None),  # 5
    (8.4054, 0.2967, 1.67),
    (2.6862, 0.3245, None),
    (3.2609, 0.3924, 1.62),
    (3.6512, 0.4613, None),
    (-4.3675, 1.0407, 1.55),  # 10
    (-1.6074, 0.03, None),
    (2.1776, 0.911, 1.54),
    (1.157, 0.8019, None),
    (0.0, 0.21, 1.52),
    (0.0, 0.6785, None),  # 15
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
