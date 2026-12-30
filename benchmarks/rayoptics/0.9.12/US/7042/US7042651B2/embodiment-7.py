"""Zoom lens, 8 elements, 3.33 to 9.37 mm, f/2.8 to 4.95. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 6
EPD = 0.17  # no value depends on it

POSITIONS = {  # d5, d11, d13, d19
    1: (5.32, 0.5, 1.62, 0.5110107),
    2: (2.64, 1.35, 3.44, 0.5371748),
    3: (0.5, 3.53, 3.42, 0.5207498),
}

ASPHERES = {  # surface: K, A4, A6, A8
    1: (0.0, -0.001115, 4.9798e-05, -2.0056e-07),
    5: (0.0, -0.0033552, -1.9526e-05, -1.5257e-06),
    7: (0.0, -0.0010088, -0.00023761, -2.5064e-06),
    11: (0.0, 0.013851, 0.0018117, 0.0007506),
    13: (0.0, 0.0012216, -0.0013739, 0.00016669),
    15: (0.0, 0.0028889, -2.8165e-05, 5.2766e-06),
}  # fmt: skip


def rows(d5, d11, d13, d19):
    """Surfaces 1 to 19: radius (0 is flat), thickness, index."""
    return [
        (-50.93, 0.5, 1.6385),  # 1
        (3.18, 0.85, None),
        (10.06, 0.98, 1.7552),
        (-10.51, 0.5, 1.6584),
        (14.65, d5, None),  # 5
        (0.0, 0.0, None),
        (3.22, 0.99, 1.6204),
        (-10.04, 0.1, None),
        (4.3, 0.89, 1.6204),
        (-7.65, 0.5, 1.7552),  # 10
        (3.58, d11, None),
        (-7.53, 0.5, 1.4875),
        (4.52, d13, None),
        (6.54, 1.5, 1.6204),
        (-6.01, 0.1, None),  # 15
        (0.0, 1.44, 1.5477),
        (0.0, 0.8, None),
        (0.0, 0.6, 1.5163),
        (0.0, d19, None),  # 19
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
