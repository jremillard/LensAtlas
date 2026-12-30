"""Projection television lens, 8 lenses, f = 224.91 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (-1.501775, -7.20318e-09, 2.55887e-12, 4.93617e-16, -4.01591e-20),
    4: (-3.694813, 2.56139e-08, 2.99889e-12, 6.98495e-16, -5.26378e-20),
    12: (5.0, -3.0129e-07, -2.17093e-11, 5.07382e-16, -2.32243e-19),
    13: (-0.906433, -2.49412e-07, -2.56663e-11, 8.50366e-16, -1.29793e-19),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (173.14426, 35.0, 1.59149),  # 1
    (775.36441, 2.205591, None),
    (285.46023, 12.0, 1.49413),
    (458.48797, 24.169502, None),
    (-4040.5285, 7.36588, 1.62421),  # 5
    (149.69856, 31.93028, None),
    (197.73486, 43.502258, 1.59149),
    (-269.39004, 7.36588, 1.62421),
    (1401.66566, 9.827972, None),
    (291.8282, 45.0, 1.59149),  # 10
    (-314.5541, 90.922822, None),
    (-1368.75226, 12.95423, 1.49413),
    (-875.33705, 35.56828, None),
    (-120.2203, 6.388897, 1.62421),
    (0.0, 15.0, 1.40186),  # 15
    (0.0, 11.0, 1.53968),
    (0.0, 0.0, None),  # 17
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
lens = build(ROWS)
out["f"] = focal_length(lens)
out["bf"] = None  # this program cannot calculate it
print(json.dumps(out))
