"""Zoom lens, 11 elements, 22.9 to 52.88 mm, f/3.9 to 5.9. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 11
EPD = 1.0  # no value depends on it

POSITIONS = {  # d8, d17, d18, d22
    1: (26.27, 0.0, 1.8, 37.74952),
    2: (10.86, 4.13, 7.88, 37.74026),
    3: (1.07, 10.2, 16.8, 37.70327),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    6: (0.0, -2.238197e-05, -1.062584e-07, 3.098938e-10, -1.455066e-12),
}  # fmt: skip


def rows(d8, d17, d18, d22):
    """Surfaces 1 to 22: radius (0 is flat), thickness, index."""
    return [
        (36.615, 1.44, 1.8061),  # 1
        (15.544, 0.54, 1.59629),
        (16.027, 7.39, None),
        (165.372, 1.2, 1.71999),
        (21.58, 0.09, 1.51282),  # 5
        (18.642, 2.62, None),
        (24.45, 4.3, 1.74077),
        (152.272, d8, None),
        (25.619, 2.6, 1.51742),
        (-62.378, 0.6, None),  # 10
        (0.0, 0.6, None),
        (20.136, 3.5, 1.51742),
        (-177.115, 0.43, None),
        (-37.539, 7.5, 1.72825),
        (17.433, 1.93, None),  # 15
        (58.669, 2.5, 1.57099),
        (-21.352, d17, None),
        (0.0, d18, None),
        (-36.137, 1.0, 1.71999),
        (70.937, 0.63, None),  # 20
        (236.02, 3.4, 1.713),
        (-29.793, d22, None),  # 22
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
