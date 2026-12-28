"""US7583450B2/example-4: zoom lens, 15 elements, 12.33 to 58.81 mm, f/2.88 to 4.08. RayOptics
0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 14

POSITIONS = {  # focal length, F-number, d5, d13, d19, d26
    1: (12.33, 2.88, 0.84223, 24.08524, 8.09555, 29.58052),
    2: (26.62, 3.5, 20.86435, 9.77242, 3.06658, 43.73719),
    3: (58.81, 4.08, 43.41045, 2.15164, 0.8, 60.80026),
}

ASPHERES = {  # surface: conic constant, A4, A6, A8, A10, A12
    6: (34.8871, 3.0812e-05, -9.6291e-08, 1.8012e-10, -2.2992e-13, -1.4937e-16),
    12: (0.0251, -3.4769e-05, 6.1141e-07, -3.8025e-09, 1.04e-11, 0.0),
    13: (-18.7766, -4.3652e-05, 5.5882e-07, -3.6933e-09, 9.8343e-12, 0.0),
    20: (0.0, -1.2143e-05, -7.3098e-09, 2.7747e-10, -3.6706e-12, 0.0),
    21: (0.0, 2.0138e-05, -3.6119e-08, 3.7265e-10, -3.9715e-12, 0.0),
}  # fmt: skip


def rows(d5, d13, d19, d26):
    """Surfaces 1 to 28: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (144.2266, 2.55, (1.84666, 23.78)),  # 1
        (80.6172, 6.2616, (1.56384, 60.67)),
        (0.0, 0.1, None),
        (52.305, 5.2077, (1.60311, 60.64)),
        (116.6412, d5, None),  # 5
        (113.5593, 0.088, (1.5194, 51.94)),
        (56.842, 1.5, (1.883, 40.76)),
        (12.042, 8.7845, None),
        (-23.676, 1.2, (1.497, 81.54)),
        (18.7895, 6.6093, (1.64769, 33.79)),  # 10
        (-29.8761, 3.1884, None),
        (-23.7859, 1.3635, (1.693, 53.14)),
        (-60.9085, d13, None),
        (0.0, 1.7, None),  # 14: stop
        (50.0908, 2.2951, (1.58913, 61.14)),  # 15
        (-140.7841, 0.15, None),
        (22.828, 4.6397, (1.54814, 45.79)),
        (-44.0128, 1.0008, (1.804, 46.57)),
        (27.3163, d19, None),
        (24.8862, 6.5073, (1.4965, 81.53)),  # 20
        (-50.5293, 0.15, None),
        (135.3961, 3.7881, (1.43875, 94.93)),
        (-44.8085, 0.15, None),
        (-180.8473, 1.234, (1.883, 40.76)),
        (19.4304, 11.2743, (1.497, 81.54)),  # 25
        (-27.2992, d26, None),
        (0.0, 4.6, (1.51633, 64.14)),
        (0.0, 1.0586, None),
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
            sm.ifcs[sm.cur_surface].profile = EvenPolynomial(
                r=radius,
                cc=conic,
                coefs=[0.0, *terms],  # starts with r^2
            )
    opm.update_model()
    return opm


def first_order(opm):
    return opm["analysis_results"]["parax_data"].fod


out = {}
for position, (focal, f_number, *spaces) in POSITIONS.items():
    lens = build(rows(*spaces), focal / f_number)
    out[f"f_{position}"] = first_order(lens).efl
    out[f"bf_{position}"] = first_order(lens).bfl
print(json.dumps(out))
