"""Zoom lens, 12 elements, 1 to 9.57 mm, f/1.85 to 1.99. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import RadialPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 13
EPD = 0.05  # no value depends on it

POSITIONS = {  # d5, d10, d19, d24
    1: (0.14, 3.29, 0.83, 0.6201404),
    2: (2.58, 0.86, 0.38, 1.068204),
    3: (3.26, 0.17, 1.16, 0.2936602),
}

ASPHERES = {  # surface: K, A3, A4, A5, A6, A7, A8, A9, A10
    11: (-1.20743, 0.00141334, 0.0167551, -0.025914, 0.0438874, 0.00693052, -0.0490181, 0.0, 0.0232183),
    16: (0.943602, 0.0, -0.0108074, 0.0, 0.015915, 0.0, -0.0201073, 0.0, 0.00864062),
}  # fmt: skip


def rows(d5, d10, d19, d24):
    """Surfaces 1 to 24: radius (0 is flat), thickness, index."""
    return [
        (10.541, 0.24, 1.84666),  # 1
        (4.637, 1.15, 1.603112),
        (-30.928, 0.04, None),
        (4.014, 0.71, 1.772499),
        (11.75, d5, None),  # 5
        (11.355, 0.14, 1.834807),
        (1.129, 0.63, None),
        (-2.226, 0.14, 1.517417),
        (1.572, 0.45, 1.84666),
        (9.857, d10, None),  # 10
        (1.614, 0.48, 1.583126),
        (8.389, 0.24, None),
        (0.0, 0.25, None),
        (2.175, 0.14, 1.84666),
        (1.411, 0.48, None),  # 15
        (3.732, 0.43, 1.583126),
        (-5.22, 0.12, 1.84666),
        (-9.751, 0.24, None),
        (0.0, d19, None),
        (2.444, 0.74, 1.696797),  # 20
        (-2.112, 0.12, 1.84666),
        (-6.931, 0.58, None),
        (0.0, 0.54, 1.51633),
        (0.0, d24, None),  # 24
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
            sm.ifcs[sm.cur_surface].profile = RadialPolynomial(
                r=radius,
                cc=conic,
                coefs=[0.0, 0.0, *terms],  # starts with r^1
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
