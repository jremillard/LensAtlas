"""US9122044B2/example-3: zoom lens, 13 elements, 16.51 to 47.56 mm, f/3.72 to 5.88. RayOptics
0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import RadialPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 10

POSITIONS = {  # focal length, F-number, d3, d9, d17, d22, d26
    1: (16.51, 3.72, 0.6, 14.59, 4.19, 2.7, 2.395354),
    2: (28.02, 4.59, 12.5, 7.91, 3.33, 13.08, 2.398521),
    3: (47.56, 5.88, 24.46, 3.32, 3.99, 25.83, 2.393051),
}

ASPHERES = {  # surface: K, A3, A4, ... A20
    6: (0.0, 7.47859e-04, -3.8511548e-04, 1.2340891e-04, -1.4512216e-05, 4.9224626e-08, 5.3518837e-08, 2.8922399e-09, -7.8957464e-11, -1.9206809e-11, -1.6348369e-12, -3.3429455e-14, -3.9515096e-15, -9.1699908e-16, -7.5966032e-17, -1.6190291e-17, 5.6101218e-18, 6.4367634e-19, -6.7743491e-20),
    7: (0.0, 2.1293827e-04, -1.0365716e-04, 3.8564009e-05, -2.1298303e-06, -7.2696706e-07, 9.2784549e-09, 8.6442641e-09, 6.6011495e-10, -2.5525493e-11, -1.1352522e-11, -1.2247058e-12, -1.3071678e-14, 1.2100724e-14, 1.9911078e-15, 1.0141975e-16, -1.7212489e-17, -3.0594651e-18, 2.2981883e-19),
    11: (0.0, 1.038182e-04, 9.2860416e-07, 4.8081294e-05, -7.7314559e-06, -1.7752078e-06, 9.2532487e-07, -1.0316617e-07, 2.4425214e-09, -9.8916429e-10, 1.3256142e-11, 3.1494408e-11, 3.7348836e-12, -3.3468939e-13, -7.6643602e-14, -1.5163312e-14, 2.1727072e-16, 5.9839667e-16, -4.2061157e-17),
    12: (0.0, 1.2113318e-04, 2.4221227e-04, -4.4443486e-05, 2.9023972e-05, -5.7680614e-06, 2.7110882e-07, -7.544401e-09, 1.9721811e-08, -3.2064288e-10, -4.9623176e-10, -7.1902252e-11, 7.3125974e-12, 6.0575799e-12, -8.0617308e-13, -1.7690125e-14, -1.1384313e-15, 1.3698153e-15, -8.3488036e-17),
    16: (0.0, 2.2290873e-04, 1.8292345e-04, -2.1345397e-05, 6.6217683e-07, 5.2310995e-08, 6.7350078e-10, -8.7617762e-11, -1.8942134e-11, -3.2360604e-12, -6.0826403e-13, -1.082073e-13, 1.5610409e-15, -3.4749193e-15, 1.6660313e-15, 8.9433027e-16, 1.2976631e-16, -7.9414254e-18, 9.1426388e-18),
    17: (0.0, 4.6872091e-04, 1.1372783e-04, -1.6205183e-05, 8.8563646e-07, -9.0066027e-09, -4.082077e-10, 1.6847526e-12, -2.8907405e-13, -6.4367525e-13, -2.577815e-13, -5.8465844e-14, -1.968033e-14, -2.0261786e-15, -1.1052586e-15, 2.6566406e-16, 1.355514e-16, 4.7565782e-18, -4.1234085e-19),
}  # fmt: skip


def rows(d3, d9, d17, d22, d26):
    """Surfaces 1 to 26: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (61.5783, 1.36, (1.92286, 18.9)),  # 1
        (41.2501, 5.2, (1.83481, 42.73)),
        (282.4552, d3, None),
        (125.0032, 1.0, (1.79952, 42.22)),
        (10.1, 5.0, None),  # 5
        (-90.9225, 1.05, (1.69098, 52.95)),
        (31.0796, 1.0, None),
        (21.5693, 2.3, (1.92286, 18.9)),
        (83.5335, d9, None),
        (0.0, 1.3, None),  # 10: stop
        (13.1073, 3.3, (1.80348, 40.44)),
        (56.5788, 1.39, None),
        (0.0, 0.71, (1.82, 30.04)),
        (12.0002, 4.0, (1.497, 81.54)),
        (-11.8769, 2.35, None),  # 15
        (-27.456, 1.0, (1.52, 61.58)),
        (38.0004, d17, None),
        (44.7479, 2.7, (1.82001, 46)),
        (-42.8808, 2.8, None),
        (-51.1632, 0.81, (1.91999, 35.85)),  # 20
        (18.4604, 3.85, (1.65328, 46.59)),
        (-163.1412, d22, None),
        (690.9746, 2.8, (1.82001, 29.41)),
        (-80.6625, 11.83, None),
        (0.0, 2.85, (1.5168, 64.2)),  # 25
        (0.0, d26, None),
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
