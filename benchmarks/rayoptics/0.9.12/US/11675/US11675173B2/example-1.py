"""US11675173B2/example-1: zoom lens, 30 elements, 9.31 to 714.87 mm, f/1.76 to 3.63. RayOptics
0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import RadialPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 31

POSITIONS = {  # focal length, F-number, d10, d20, d22, d30
    1: (9.31, 1.76, 2.9805, 291.0607, 1.4039, 3.1416),
    2: (714.87, 3.63, 191.1402, 3.9921, 1.994, 101.4605),
}

ASPHERES = {  # surface: K, A3, A4, ... A10
    11: (0.0, 1.8505954e-21, 4.0660287e-07, -6.479624e-09, 8.4021729e-10, -4.5016908e-11, 4.3463314e-13, 3.5919548e-14, -8.9257498e-16),
    22: (0.0, -7.1721817e-22, 1.6421968e-07, -5.6511999e-09, 1.7414539e-10, 7.4176985e-13, -9.7299399e-14, 1.1281878e-15, -4.4848875e-19),
    26: (0.0, 6.6507804e-22, -2.8081272e-07, -8.0962001e-09, 2.8172499e-10, -1.6052722e-12, -1.0541094e-13, 2.1399424e-15, -1.0917621e-17),
}  # fmt: skip


def rows(d10, d20, d22, d30):
    """Surfaces 1 to 59: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (2149.2163, 4.4, (1.834, 37.16)),  # 1
        (364.4008, 1.81, None),
        (357.1559, 24.58, (1.43387, 95.18)),
        (-629.0299, 32.85, None),
        (363.87, 15.62, (1.43387, 95.18)),  # 5
        (0.0, 0.12, None),
        (310.1672, 17.84, (1.43387, 95.18)),
        (0.0, 2.9, None),
        (173.0993, 14.67, (1.43875, 94.94)),
        (310.0848, d10, None),  # 10
        (109963.7968, 2.8, (1.90366, 31.31)),
        (56.5266, 8.63, None),
        (-84.607, 1.6, (2.001, 29.13)),
        (321.4052, 6.67, None),
        (-62.2824, 1.6, (1.95375, 32.32)),  # 15
        (115.456, 6.94, (1.89286, 20.36)),
        (-73.9497, 0.12, None),
        (962.3821, 7.71, (1.80518, 25.43)),
        (-51.378, 1.62, (1.804, 46.58)),
        (2303.8825, d20, None),  # 20
        (170.3657, 9.78, (1.497, 81.54)),
        (-209.1383, d22, None),
        (137.4359, 11.91, (1.437, 95.1)),
        (-175.809, 2.0, (1.5927, 35.31)),
        (-597.2019, 0.25, None),  # 25
        (188.3526, 9.31, (1.437, 95.1)),
        (-195.4929, 0.12, None),
        (247.3158, 2.0, (1.8, 29.84)),
        (94.085, 12.05, (1.437, 95.1)),
        (-217.6314, d30, None),  # 30
        (0.0, 5.07, None),  # 31: stop
        (-188.344, 1.4, (1.7725, 49.6)),
        (62.0923, 0.12, None),
        (43.4903, 4.55, (1.80518, 25.42)),
        (151.4362, 2.03, None),  # 35
        (-188.3403, 1.4, (1.48749, 70.24)),
        (72.1812, 9.26, None),
        (-50.3918, 3.25, (1.8044, 39.59)),
        (63.98, 8.13, (1.80518, 25.43)),
        (-46.8126, 0.34, None),  # 40
        (-50.8827, 1.66, (1.95375, 32.32)),
        (56.958, 7.38, (1.72916, 54.68)),
        (-73.691, 0.12, None),
        (215.7126, 10.98, (1.738, 32.26)),
        (-215.7126, 8.81, None),  # 45
        (182.754, 17.06, (1.67003, 47.23)),
        (-103.9363, 0.12, None),
        (148.701, 2.9, (1.95375, 32.32)),
        (44.821, 0.85, None),
        (44.9406, 10.13, (1.51633, 64.14)),  # 50
        (-64.7286, 0.12, None),
        (65.641, 5.19, (1.48749, 70.24)),
        (-65.641, 1.85, (1.95375, 32.32)),
        (0.0, 0.25, None),
        (0.0, 1.0, (1.51633, 64.14)),  # 55
        (0.0, 11.8229, None),
        (0.0, 33.0, (1.60859, 46.44)),
        (0.0, 13.2, (1.51633, 64.05)),
        (0.0, 5.5064, None),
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
                coefs=[0.0, 0.0, *terms],  # starts with r^1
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
