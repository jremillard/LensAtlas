"""Miniature camera lens, 6 elements, 3.722 mm, f/2. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 0.19  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16
    1: (0.31153, -0.01951026, 0.003918869, -0.017117866, 0.011794248, -0.009394876, 0.002324383, -0.002452063),
    2: (0.64304, -0.015998501, -0.00655403, 0.004877762, -0.000846228, -0.011342559, 0.007505319, -0.002810159),
    3: (-19.414, 0.022099818, -0.036770118, -0.002529522, 0.038066651, -0.066982314, 0.032797902, -0.003232003),
    4: (0.5203, -0.045301237, -0.021568442, -0.035752572, 0.059713786, -0.064952585, 0.027381494, -0.002348103),
    5: (0.0, -0.08916502, -0.040800856, -0.051143338, -0.004304867, 0.027728764, 0.003485067, -0.002577487),
    6: (0.0, -0.050765017, 0.042238802, -0.14238344, 0.1515349, -0.087952363, 0.021274716, 5.3318e-05),
    7: (3.5824, -0.032745237, 0.050677988, 0.069982467, -0.057192893, -0.012838064, 0.020737046, -0.003907834),
    8: (-0.30907, 0.00486865, -0.036515157, 0.063333908, -0.036444268, 0.018208947, -0.003028976, -0.000104574),
    9: (-9.7482, 0.005047725, -0.18933703, 0.36157689, -0.43074223, 0.30135757, -0.11137718, 0.016593999),
    10: (-20.909, -0.15696086, 0.24176498, -0.25728564, 0.17115481, -0.063897111, 0.0124, -0.000972),
    11: (-8.8263, -0.15696086, 0.029212335, -0.002232876, -0.000216427, 1.02e-05, 6.91e-06, -6.36e-07),
    12: (-4.6517, -0.10452469, 0.01671444, -0.0029299, 0.000304936, -1.72e-05, 4.62e-07, -1.17e-08),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (1.875, 0.313, 1.4988),  # 1
    (2.171, 0.226, None),
    (3.76, 0.342, 2.0758),
    (10.04, 0.323, None),
    (29.954, 0.252, 1.6779),  # 5
    (29.852, 0.231, None),
    (-2.964, 0.557, 1.53),
    (-1.477, 0.041, None),
    (-1.541, 0.264, 1.614),
    (-5.506, 0.186, None),  # 10
    (1.314, 0.847, 1.5287),
    (1.64749, 0.707, None),
    (0.0, 0.21, 1.5168),
    (0.0, 0.694, None),  # 14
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
