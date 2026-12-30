"""Zoom lens, 9 elements, 6 to 23.18 mm, f/2.85 to 4.81. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 10
EPD = 0.3  # no value depends on it

POSITIONS = {  # d3, d9, d16, d18
    1: (1.3, 13.73, 1.86, 3.39),
    2: (9.73, 4.5, 5.75, 4.98),
    3: (17.04, 1.5, 21.84, 2.69),
}

ASPHERES = {  # surface: K, A4, A6, A8
    4: (-355.2153, 0.000103, -4.6263e-07, 1.1657e-09),
    15: (20900.0, -0.00020237, 1.3359e-06, 1.9654e-06),
    16: (0.5117, 0.00043126, 2.435e-06, 3.0521e-06),
}  # fmt: skip


def rows(d3, d9, d16, d18):
    """Surfaces 1 to 23: radius (0 is flat), thickness, index."""
    return [
        (34.76, 1.5, 1.84666),  # 1
        (29.82, 4.99, 1.58313),
        (372.16, d3, None),
        (435.64, 1.2, 1.8061),
        (6.85, 3.11, None),  # 5
        (98.9, 1.1, 1.741),
        (10.14, 0.4, None),
        (9.72, 2.73, 1.80518),
        (165.87, d9, None),
        (0.0, 1.0, None),  # 10
        (7.22, 3.7, 1.7725),
        (-23.01, 0.65, None),
        (-12.89, 1.02, 1.84666),
        (12.44, 0.59, None),
        (828.06, 1.74, 1.788),  # 15
        (-18.69, d16, None),
        (13.97, 4.26, 1.51633),
        (-35.32, d18, None),
        (0.0, 1.2, 1.51633),
        (0.0, 1.56, 1.54771),  # 20
        (0.0, 0.6, None),
        (0.0, 0.5, 1.51633),
        (0.0, 1.0, None),  # 23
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
