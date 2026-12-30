"""Miniature camera lens, 6 elements, 6.11 mm, f/2.1. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 0.3  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16
    2: (-0.34755, -0.0019752, 0.0043369, 0.0012596, 0.00034002, -0.00069981, 0.0, 0.0),
    3: (-0.18281, 0.010401, -0.040659, 0.047444, -0.018086, 0.0014057, 0.0, 0.0),
    4: (0.010323, 0.012072, -0.045312, 0.038229, -0.013155, 0.00018481, 0.00033685, 0.0),
    5: (-90.0, -0.016784, 0.015765, 0.0027856, -0.0077414, 0.0024432, 6.9461e-05, 0.0),
    6: (-65.735, -0.11005, 0.25024, -0.1564, 0.018075, 0.019089, -0.005472, 0.0),
    7: (-35.792, 0.031402, 0.12039, 0.076367, -0.16332, 0.083971, 0.0, 0.0),
    8: (2.2728, -0.11651, 0.26839, -0.16116, 0.0301, 0.011755, -0.0053477, 0.0),
    9: (-30.531, -0.016991, 0.15787, -0.065293, -0.030079, 0.038093, -0.011115, 0.0),
    10: (38.81, -0.061389, -0.032044, 0.027393, -0.024002, 0.0052993, -0.0013836, 0.0),
    11: (4.3885, -0.032645, -0.020953, 0.015463, -0.008652, 0.0013712, -0.00012212, 2.6258e-05),
    12: (-8.0952, -0.12019, 0.033627, 0.0066521, -0.0097286, 0.003518, -0.00052513, 5.8744e-06),
    13: (-26.636, -0.11438, 0.037021, -0.0074968, -0.00012315, 0.00037273, -7.833e-05, 0.0),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, -0.59, None),  # 1
    (2.001, 0.176, 1.545),
    (1.852, 0.019, None),
    (1.656, 1.102, 1.545),
    (-12.629, 0.207, None),  # 5
    (105.753, 0.216, 1.688),
    (3.257, 0.611, None),
    (18.407, 0.232, 1.544),
    (3.735, 0.712, None),
    (-10.203, 0.495, 1.688),  # 10
    (-3.871, 0.924, None),
    (-3.126, 0.301, 1.534),
    (-26.637, 0.278, None),
    (0.0, 0.102, 1.517),
    (0.0, 0.416, None),  # 15
]


def build(table, distance=1e10, first=1):
    """first: number of the first row in the lens."""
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
        if first + i - 1 in ASPHERES:
            conic, *terms = ASPHERES[first + i - 1]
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
radius, thickness, index = ROWS[1]
out["f_element1"] = focal_length(build([(radius, thickness, index), (ROWS[2][0], 0.0, None)], first=2))
radius, thickness, index = ROWS[3]
out["f_element2"] = focal_length(build([(radius, thickness, index), (ROWS[4][0], 0.0, None)], first=4))
radius, thickness, index = ROWS[5]
out["f_element3"] = focal_length(build([(radius, thickness, index), (ROWS[6][0], 0.0, None)], first=6))
radius, thickness, index = ROWS[7]
out["f_element4"] = focal_length(build([(radius, thickness, index), (ROWS[8][0], 0.0, None)], first=8))
radius, thickness, index = ROWS[9]
out["f_element5"] = focal_length(build([(radius, thickness, index), (ROWS[10][0], 0.0, None)], first=10))
radius, thickness, index = ROWS[11]
out["f_element6"] = focal_length(build([(radius, thickness, index), (ROWS[12][0], 0.0, None)], first=12))
print(json.dumps(out))
