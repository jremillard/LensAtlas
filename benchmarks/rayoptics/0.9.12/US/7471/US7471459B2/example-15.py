"""Zoom lens, 6 elements, 6.61 to 19.108 mm, f/3.48 to 5.8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 0.33  # no value depends on it

POSITIONS = {  # d4, d9, d11
    1: (13.97, 2.98, 5.54),
    2: (4.45, 3.71, 9.39),
    3: (0.9, 3.63, 13.94),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (-13.399, 0.00100692, -5.17345e-05, 2.70682e-06, -8.69858e-08),
    4: (4.762, -0.000939622, 1.08563e-05, -5.52833e-07, -3.72262e-08),
    6: (-1.661, 0.00281854, 3.99977e-05, 1.4303e-06, 1.39779e-07),
    9: (-1.556, 0.00579158, 0.000527276, 2.64149e-07, 1.62265e-05),
    10: (-14.699, 0.00127364, 0.000139733, 2.54309e-05, -7.92228e-07),
    11: (0.0, 0.000613478, 0.000152095, 7.94767e-06, 1.36613e-06),
}  # fmt: skip


def rows(d4, d9, d11):
    """Surfaces 1 to 15: radius (0 is flat), thickness, index."""
    return [
        (19.064, 0.8, 1.7725),  # 1
        (5.104, 1.87, None),
        (10.613, 1.5, 1.82114),
        (17.74, d4, None),
        (0.0, -0.5, None),  # 5
        (4.218, 1.25, 1.8061),
        (16.475, 0.5, 1.72825),
        (3.0, 1.98, 1.58313),
        (6.705, d9, None),
        (15.406, 1.2, 1.52511),  # 10
        (679.942, d11, None),
        (0.0, 0.5, 1.51633),
        (0.0, 0.5, None),
        (0.0, 0.5, 1.51633),
        (0.0, 0.4, None),  # 15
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
table = rows(*POSITIONS[1])
lens = build(table)
out["f_1"] = focal_length(lens)
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
print(json.dumps(out))
