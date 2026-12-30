"""Zoom lens, 7 elements, 37.9 to 6.7 mm, f/2.12 to 1.83. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 9
EPD = 0.33  # no value depends on it

POSITIONS = {  # d4, d8, d9, d14, d16
    1: (20.455, 1.65, 5.7, 3.75, 3.090796),
    2: (12.014, 10.091, 2.33, 7.12, 3.089406),
    3: (1.0, 21.105, 4.369, 5.081, 3.088692),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    8: (0.0, -0.00023031, -6.0552e-06, 1.9549e-07, -4.5141e-09, -1.0383e-10),
    10: (0.0, -4.5072e-05, -6.0399e-07, 5.2402e-08, -1.601e-09, 1.5809e-11),
    14: (0.0, 0.00014732, 1.634e-06, -1.0337e-07, 1.38e-08, -4.6038e-10),
}  # fmt: skip


def rows(d4, d8, d9, d14, d16):
    """Surfaces 1 to 16: radius (0 is flat), thickness, index."""
    return [
        (20.634, 1.3, 1.8335),  # 1
        (14.839, 1.0, None),
        (16.057, 4.3, 1.6968),
        (453.93, d4, None),
        (-65.462, 1.0, 1.7545),  # 5
        (6.393, 2.25, None),
        (19.739, 1.925, 1.84666),
        (45.139, d8, None),
        (0.0, d9, None),
        (12.512, 3.2, 1.7725),  # 10
        (170.856, 4.2, None),
        (33.315, 1.3, 1.8335),
        (8.489, 3.2, 1.7725),
        (-73.627, d14, None),
        (0.0, 5.5, 1.5168),  # 15
        (0.0, d16, None),  # 16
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
