"""Miniature camera lens, 7 elements, 4.63 mm, f/1.8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 0.23  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    1: (0.2704, -0.0048664, -0.0028925, 0.012974, -0.032017, 0.053838, -0.055334, 0.032888, -0.010219, 0.0012604),
    2: (0.2749, -0.011626, -0.04339, 0.19539, -0.48488, 0.72849, -0.67133, 0.36931, -0.11089, 0.013876),
    3: (-4.101, -0.081632, -0.0060587, -0.0053651, 0.071243, -0.15741, 0.18687, -0.12711, 0.046173, -0.0070589),
    4: (0.2729, -0.072079, -0.0032309, -0.028217, 0.10753, -0.15381, 0.13619, -0.075451, 0.023372, -0.0031274),
    5: (-1.1709, -0.005432, 0.010978, -0.085857, 0.19161, -0.23774, 0.18822, -0.09357, 0.027248, -0.0035904),
    6: (61.4065, -0.01845, -0.019538, 0.092408, -0.18334, 0.21676, -0.14893, 0.052866, -0.0062305, -0.00045696),
    7: (0.3434, -0.025005, -0.13296, 0.44128, -0.7533, 0.82776, -0.59061, 0.25954, -0.063163, 0.0064831),
    8: (18.9398, -0.088758, -0.0018051, 0.081985, -0.10869, 0.096908, -0.061203, 0.024435, -0.0053608, 0.00048984),
    9: (-18.9817, -0.027254, -0.0069672, -0.001684, 0.018041, -0.019265, 0.0097839, -0.0028416, 0.00046572, -3.3303e-05),
    10: (-63.7943, -0.022137, 0.032554, -0.048158, 0.039056, -0.018757, 0.0054699, -0.0009586, 9.5454e-05, -4.3001e-06),
    11: (-5.7946, -0.032521, -0.015122, 0.020028, -0.020162, 0.011197, -0.0035303, 0.00063422, -6.0255e-05, 2.3463e-06),
    12: (-6.0874, -0.024738, 0.0065119, -0.012699, 0.0073995, -0.0022657, 0.00040902, -4.318e-05, 2.4474e-06, -5.7144e-08),
    13: (-1.248, -0.035482, 0.01749, -0.0049314, 0.0013802, -0.00029504, 4.0866e-05, -3.4578e-06, 1.6332e-07, -3.3116e-09),
    14: (-80.0, -0.027084, 0.0085246, -0.0025716, 0.00074588, -0.00014786, 1.7863e-05, -1.2667e-06, 4.8683e-08, -7.8598e-10),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (2.0404, 0.5129, 1.55),  # 1
    (3.9142, 0.4112, None),
    (4.3948, 0.2765, 1.67),
    (3.3487, 0.1159, None),
    (8.196, 0.4, 1.55),  # 5
    (-13.158, 0.3038, None),
    (-3.3964, 0.4223, 1.68),
    (-7.3628, 0.1074, None),
    (8.3244, 0.45, 1.61),
    (-4.7275, 0.5272, None),  # 10
    (2.395, 0.3511, 1.67),
    (2.1352, 0.8051, None),
    (-3.1727, 0.35, 1.62),
    (-400.0, 0.1308, None),
    (0.0, 0.2343, 1.52),  # 15
    (0.0, 0.435, None),  # 16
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
