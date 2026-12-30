"""Zoom lens, 9 elements, 6.5 to 62.6 mm, f/2.8 to 4. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 10
EPD = 0.32  # no value depends on it

POSITIONS = {  # d3, d9, d15, d17
    1: (0.8, 26.4, 8.0, 3.7),
    2: (17.2, 9.1, 10.8, 7.3),
    3: (26.9, 1.5, 26.7, 3.9),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    11: (0.519, -0.00018, -3.29e-06, 1.9e-07, -8.64e-09),
    12: (0.0, -8.27e-05, -2.1e-06, 1.13e-07, -6.56e-09),
    16: (0.0, -0.00092, 2.48e-06, -2.85e-07, -4.99e-08),
    17: (0.0, -0.00108, 2.08e-05, -1.4e-06, 7.26e-10),
}  # fmt: skip


def rows(d3, d9, d15, d17):
    """Surfaces 1 to 21: radius (0 is flat), thickness, index."""
    return [
        (28.32, 1.0, 1.84666),  # 1
        (18.21, 5.1, 1.58267),
        (-170.41, d3, None),
        (-45.4, 0.9, 1.883),
        (11.39, 3.0, None),  # 5
        (-16.65, 0.9, 1.883),
        (237.3, 0.3, None),
        (37.64, 2.1, 1.92286),
        (-30.87, d9, None),
        (0.0, 0.8, None),  # 10
        (16.54, 2.2, 1.6935),
        (-25.07, 0.2, None),
        (6.16, 3.2, 1.497),
        (16.22, 0.8, 1.80518),
        (4.91, d15, None),  # 15
        (25.09, 2.1, 1.58913),
        (-26.13, d17, None),
        (0.0, 0.9, 1.54771),
        (0.0, 0.5, None),
        (0.0, 0.5, 1.51633),  # 20
        (0.0, 0.6, None),  # 21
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
