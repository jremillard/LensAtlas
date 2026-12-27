"""US10527827B2/example-4: zoom lens, 23 elements, 7.876 to 174.85 mm, f/1.87 to 2.76. RayOptics
0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 26

POSITIONS = {  # focal length, F-number, d12, d19, d22, d25, d31
    1: (7.876, 1.87, 1.0, 1.399, 67.445, 12.126, 35.0),
    2: (24.337, 1.87, 34.069, 5.517, 15.054, 17.783, 44.547),
    3: (75.06, 1.87, 54.778, 4.161, 3.637, 14.106, 40.289),
    4: (174.85, 2.76, 61.156, 1.479, 3.693, 1.05, 49.592),
}

ASPHERES = {  # surface: K, A4, A6, ... A18
    3: (-0.01357009, -4.6911322e-08, -3.4472394e-11, -2.7479552e-14, 2.881199e-16, -5.5226095e-19, 4.8981188e-22, -2.1113824e-25, 3.5704113e-29),
    10: (0.0, -8.7045665e-08, 2.1581089e-11, -2.3439371e-13, 7.1599881e-16, -1.0858589e-18, 8.902663e-22, -3.7802256e-25, 6.5350697e-29),
    13: (0.0, 9.6934359e-07, -1.8184817e-08, 5.887053e-10, -1.3037015e-11, 1.6872782e-13, -1.2306581e-15, 4.6592171e-18, -7.1110553e-21),
}  # fmt: skip


def rows(d12, d19, d22, d25, d31):
    """Surfaces 1 to 45: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (-221.99105, 2.0, (1.738, 32.26)),  # 1
        (153.82299, 7.269, None),
        (333.81451, 7.052, (1.43387, 95.18)),
        (-222.16917, 0.12, None),
        (234.03532, 7.326, (1.43387, 95.18)),  # 5
        (-263.2853, 8.312, None),
        (182.0072, 6.277, (1.43387, 95.18)),
        (-387.65597, 0.12, None),
        (140.32708, 5.686, (1.53775, 74.7)),
        (-4833.8006, 0.8, None),  # 10
        (71.0377, 4.813, (1.72916, 54.68)),
        (129.42846, d12, None),
        (123.16141, 1.06, (2.001, 29.13)),
        (18.53891, 4.36, None),
        (-71.63236, 0.8, (1.95375, 32.32)),  # 15
        (149.45259, 1.339, None),
        (-62.00475, 5.076, (1.89286, 20.36)),
        (-13.96697, 0.8, (1.95375, 32.32)),
        (790.57975, d19, None),
        (97.85985, 3.357, (1.8, 29.84)),  # 20
        (-35.30657, 0.8, (1.90366, 31.31)),
        (-55.64107, d22, None),
        (-32.34886, 0.81, (1.834, 37.21)),
        (49.3459, 2.938, (1.89286, 20.36)),
        (-87.84128, d25, None),  # 25
        (0.0, 2.0, None),  # 26: stop
        (-498.95776, 2.965, (1.8061, 40.93)),
        (-47.36962, 0.12, None),
        (59.00053, 5.937, (1.51633, 64.14)),
        (-39.48375, 1.0, (1.95375, 32.32)),  # 30
        (-301.88912, d31, None),
        (154.5807, 4.182, (1.58913, 61.13)),
        (-51.57208, 2.0, None),
        (44.51777, 5.325, (1.48749, 70.24)),
        (-59.55806, 1.0, (1.95375, 32.32)),  # 35
        (52.22024, 1.585, None),
        (85.44256, 5.876, (1.48749, 70.24)),
        (-28.58618, 1.0, (1.95375, 32.32)),
        (-75.90931, 2.022, None),
        (104.79341, 3.496, (1.69895, 30.13)),  # 40
        (-64.87358, 0.3, None),
        (0.0, 1.0, (1.51633, 64.14)),
        (0.0, 33.0, (1.60859, 46.44)),
        (0.0, 13.2, (1.51633, 64.05)),
        (0.0, 10.437, None),  # 45
    ]


def build(table, epd):
    opm = OpticalModel()
    opm.radius_mode = True
    sm, osp = opm["seq_model"], opm["optical_spec"]
    osp["pupil"] = PupilSpec(osp, key=["object", "epd"], value=epd)
    osp["fov"] = FieldSpec(osp, key=["object", "angle"], value=1.0, flds=[0.0, 1.0])
    osp["wvls"] = WvlSpec([(WAVELENGTH, 1.0)], ref_wl=0)
    sm.do_apertures = False
    sm.gaps[0].thi = 1e10
    for number, (radius, thickness, glass) in enumerate(table, start=1):
        sm.add_surface([radius, thickness, *(glass or ())])
        if number == STOP:
            sm.set_stop()
        if number in ASPHERES:
            conic, *terms = ASPHERES[number]
            sm.ifcs[sm.cur_surface].profile = EvenPolynomial(
                r=radius,
                cc=conic,
                coefs=[0.0, *terms],  # starts with r^2
            )
    opm.update_model()
    return opm


def first_order(opm):
    return opm["analysis_results"]["parax_data"].fod


out = {}
for position, (focal, f_number, *spaces) in POSITIONS.items():
    table = rows(*spaces)
    lens = build(table, focal / f_number)
    out[f"f_{position}"] = first_order(lens).efl
print(json.dumps(out))
