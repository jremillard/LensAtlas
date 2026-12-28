"""US11635601B2/example-4: zoom lens, 17 elements, 46.35 to 97.08 mm, f/4.1 to 4.11. RayOptics
0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import RadialPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 13

POSITIONS = {  # focal length, F-number, d3, d12, d28
    1: (46.35, 4.1, 1.27, 19.87, 4.0),
    2: (64.38, 4.1, 10.25, 12.79, 13.27),
    3: (97.08, 4.11, 22.97, 5.25, 24.49),
}

ASPHERES = {  # surface: K, A4, A5, ... A16
    6: (0.0, 1.7125285e-06, 0.0, -1.3168943e-09, 0.0, -8.0881844e-12, 0.0, 1.080487e-15, 0.0, 1.9331938e-17, 0.0, 2.0069295e-20, 0.0, -1.5048799e-22),
    7: (0.0, 9.3678937e-07, 0.0, -3.7632453e-09, 0.0, -1.772334e-12, 0.0, -2.5289039e-15, 0.0, 2.6006644e-18, 0.0, 1.9971973e-20, 0.0, -3.5697344e-23),
    14: (0.0, -4.4334085e-06, 0.0, -1.2088084e-09, 0.0, 3.9766671e-12, 0.0, -3.8183155e-16, 0.0, -2.6656364e-17, 0.0, -4.30997e-20, 0.0, 7.7056746e-22),
    15: (0.0, 3.0884873e-06, 0.0, 3.236795e-09, 0.0, -7.3780444e-13, 0.0, -1.4999559e-15, 0.0, 6.4846461e-18, 0.0, -4.9099932e-21, 0.0, 3.1577879e-22),
    19: (0.0, 1.3433639e-06, 8.0128255e-08, -1.4312453e-10, -2.2051395e-11, 2.0466507e-13, 6.0903977e-14, 7.0910351e-15, 3.148722e-16, -1.2920936e-17, 7.5383024e-19, -7.3310627e-19, 2.7485269e-20, -7.6507724e-22),
}  # fmt: skip


def rows(d3, d12, d28):
    """Surfaces 1 to 32: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (60.0795, 1.75, (1.91082, 35.25)),  # 1
        (38.582, 10.68, (1.6968, 55.53)),
        (416.6928, d3, None),
        (130.7211, 1.4, (2.00069, 25.46)),
        (29.3295, 7.86, None),  # 5
        (-98.1999, 5.33, (1.58313, 59.38)),
        (-41.3675, 0.83, None),
        (-38.099, 1.11, (1.48749, 70.24)),
        (32.3948, 7.01, (1.85896, 22.73)),
        (-349.819, 10.17, None),  # 10
        (-45.5542, 0.95, (1.60311, 60.64)),
        (3302.2488, d12, None),
        (0.0, 2.0, None),  # 13: stop
        (34.9566, 6.2, (1.6935, 53.2)),
        (-113.3501, 3.44, None),  # 15
        (-865.6262, 1.07, (1.68893, 31.07)),
        (22.9444, 8.18, (1.43875, 94.66)),
        (-57.0952, 1.43, None),
        (-82.5912, 0.8, (1.62426, 23.43)),
        (-59.0596, 1.7, (1.48749, 70.24)),  # 20
        (54.6885, 3.65, None),
        (32.9464, 8.94, (1.497, 81.54)),
        (-42.5921, 3.1, None),
        (-255.7067, 1.23, (1.60562, 43.71)),
        (151.108, 2.64, (1.56384, 60.67)),  # 25
        (-174.429, 15.57, None),
        (-18.9094, 1.2, (1.90043, 37.37)),
        (-38.0404, d28, None),
        (-76.7125, 4.0, (2.00272, 19.32)),
        (-50.3441, 24.14, None),  # 30
        (0.0, 3.2, (1.5168, 64.2)),
        (0.0, 1.0, None),
    ]


def build(table, epd):
    opm = OpticalModel()
    opm.radius_mode = True
    sm, osp = opm["seq_model"], opm["optical_spec"]
    osp["pupil"] = PupilSpec(osp, key=["object", "epd"], value=epd)
    osp["fov"] = FieldSpec(osp, key=["object", "angle"], value=1.0, flds=[0.0, 1.0])
    osp["wvls"] = WvlSpec([(WAVELENGTH, 1.0)], ref_wl=0)
    sm.do_apertures = False
    sm.gaps[0].thi = 1e10
    for number, (radius, thickness, glass) in enumerate(table, start=1):
        sm.add_surface([radius, thickness, *(glass or ())])
        if number == STOP:
            sm.set_stop()
        if number in ASPHERES:
            conic, *terms = ASPHERES[number]
            sm.ifcs[sm.cur_surface].profile = RadialPolynomial(
                r=radius,
                cc=conic,
                coefs=[0.0, 0.0, 0.0, *terms],  # starts with r^1
            )
    opm.update_model()
    return opm


def first_order(opm):
    return opm["analysis_results"]["parax_data"].fod


out = {}
for position, (focal, f_number, *spaces) in POSITIONS.items():
    table = rows(*spaces)
    lens = build(table, focal / f_number)
    out[f"f_{position}"] = first_order(lens).efl
print(json.dumps(out))
