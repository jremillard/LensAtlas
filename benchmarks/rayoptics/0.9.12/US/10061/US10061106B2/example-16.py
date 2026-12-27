"""US10061106B2/example-16: zoom lens, 17 elements, 12.36 to 98 mm, f/4.08. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 13

POSITIONS = {  # focal length, F-number, d5, d12, d23, d26
    1: (12.36, 4.08, 0.8, 37.38, 3.28, 3.97),
    2: (34.63, 4.08, 26.73, 14.09, 10.98, 11.93),
    3: (98.0, 4.08, 54.1, 1.3, 21.27, 12.63),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    6: (0.0, 2.05267e-07, 1.11693e-07, -4.56214e-10, 7.21619e-13, 0.0, 0.0),
    7: (0.0, -1.92544e-05, 7.37941e-08, -2.92949e-11, 1.49465e-11, -1.61994e-13, 5.47982e-16),
    14: (0.0, -1.2852e-05, -7.10602e-08, 1.20613e-10, -1.29681e-13, 0.0, 0.0),
    15: (0.0, 8.98467e-06, -9.15893e-08, 2.91742e-10, -8.64068e-13, 0.0, 0.0),
    23: (0.0, 3.1226e-06, 1.05725e-08, -8e-11, 0.0, 0.0, 0.0),
    29: (0.0, 4.74827e-06, -4.34195e-08, 6.9505e-11, -1.89705e-13, 0.0, 0.0),
}  # fmt: skip


def rows(d5, d12, d23, d26):
    """Surfaces 1 to 31: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (95.949, 2.5, (1.85478, 24.8)),  # 1
        (68.626, 7.09, (1.497, 81.54)),
        (-8377.942, 0.15, None),
        (61.585, 5.04, (1.497, 81.54)),
        (177.353, d5, None),  # 5
        (716.535, 1.65, (1.88227, 37.18)),
        (15.145, 7.37, None),
        (-21.58, 1.0, (1.59282, 68.62)),
        (36.981, 4.78, (2.00069, 25.46)),
        (-38.844, 1.28, None),  # 10
        (-22.082, 1.2, (1.83481, 42.73)),
        (-49.197, d12, None),
        (0.0, 1.5, None),  # 13: stop
        (23.676, 4.56, (1.58253, 59.32)),
        (-439.208, 4.9, None),  # 15
        (172.588, 3.04, (1.497, 81.54)),
        (-41.929, 0.5, None),
        (81.016, 1.0, (1.91082, 35.25)),
        (17.182, 4.64, (1.497, 81.54)),
        (-209.248, 1.2, None),  # 20
        (28.562, 0.8, (1.85478, 24.8)),
        (21.421, 4.2, (1.58253, 59.32)),
        (-116.583, d23, None),
        (287.459, 0.9, (1.83481, 42.73)),
        (11.939, 2.98, (1.80809, 22.76)),  # 25
        (19.021, d26, None),
        (30.0, 1.2, (2.001, 29.13)),
        (20.47, 9.99, (1.51593, 64.25)),
        (-30.111, 13.36, None),
        (0.0, 4.0, (1.51633, 64.14)),  # 30
        (0.0, 0.8, None),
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
    table = rows(*spaces)
    lens = build(table, focal / f_number)
    out[f"f_{position}"] = first_order(lens).efl
print(json.dumps(out))
