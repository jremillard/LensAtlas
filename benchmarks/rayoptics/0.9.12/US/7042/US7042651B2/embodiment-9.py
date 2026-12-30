"""Zoom lens, 8 elements, 3.33 to 9.37 mm, f/2.8 to 4.93. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 0.17  # no value depends on it

POSITIONS = {  # d4, d10, d14, d20
    1: (6.09, 0.5, 1.46, 0.5154427),
    2: (3.13, 1.42, 3.5, 0.5224096),
    3: (0.69, 4.4, 2.97, 0.5339462),
}

ASPHERES = {  # surface: K, A4, A6, A8
    1: (0.0, 0.0048626, -0.00025107, 9.2245e-06),
    4: (0.0, 0.00035638, -8.5272e-05, -1.1454e-06),
    6: (0.0, -0.00021138, -7.4751e-05, -6.3469e-06),
    10: (0.0, 0.0077897, 0.00076306, 0.00018375),
    14: (0.0, -0.0032368, -0.0009036, -3.8692e-05),
    16: (0.0, 0.0021287, -4.2152e-05, 8.9406e-07),
}  # fmt: skip


def rows(d4, d10, d14, d20):
    """Surfaces 1 to 20: radius (0 is flat), thickness, index."""
    return [
        (-5.75, 0.5, 1.5891),  # 1
        (3.47, 0.59, None),
        (5.82, 0.94, 1.7552),
        (31.33, d4, None),
        (0.0, 0.0, None),  # 5
        (3.95, 0.91, 1.6204),
        (-11.2, 0.23, None),
        (4.74, 0.93, 1.6204),
        (-6.12, 0.5, 1.7215),
        (4.17, d10, None),  # 10
        (-3.02, 0.5, 1.4875),
        (-3.58, 0.1, None),
        (5.39, 0.5, 1.4875),
        (2.61, d14, None),
        (6.96, 1.5, 1.5891),  # 15
        (-6.11, 0.1, None),
        (0.0, 1.44, 1.5477),
        (0.0, 0.8, None),
        (0.0, 0.6, 1.5163),
        (0.0, d20, None),  # 20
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
