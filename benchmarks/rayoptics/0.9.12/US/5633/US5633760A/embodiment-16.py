"""Zoom lens, 7 elements, 28.388 to 54.877 mm, f/4 to 7.7. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 10
EPD = 1.0  # no value depends on it

POSITIONS = {  # d10, d14
    1: (12.1985, 6.461545),
    2: (6.3465, 20.285913),
    3: (2.5791, 37.48996),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    2: (1.99, 5.275e-05, 6.119e-07, 2.883e-09, 9.026e-11),
    11: (-1.9183, 3.001e-05, 3.118e-07, -1.809e-09, 2.062e-11),
}  # fmt: skip


def rows(d10, d14):
    """Surfaces 1 to 14: radius (0 is flat), thickness, index."""
    return [
        (45.9137, 1.507, 1.7424),  # 1
        (17.0879, 3.1395, None),
        (50.088, 3.3907, 1.62588),
        (-17.9024, 0.9795, None),
        (-11.103, 1.507, 1.80384),  # 5
        (106.4617, 3.3907, 1.56384),
        (-11.5964, 0.2512, None),
        (5111.9225, 2.7628, 1.5186),
        (-15.7397, 1.5729, None),
        (0.0, d10, None),  # 10
        (-32.5949, 3.0139, 1.7424),
        (-24.8415, 6.0278, None),
        (-10.9165, 1.507, 1.7481),
        (-37.6591, d14, None),  # 14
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
