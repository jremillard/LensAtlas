"""US8416505B2/example-3: zoom lens, 11 elements, 4.52 to 69.3 mm, f/2.86 to 6.13. RayOptics
0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 12

POSITIONS = {  # focal length, F-number, d5, d11, d17, d19, d21, d25
    1: (4.52, 2.86, 0.46, 15.4, 3.41, 0.76, 1.2, 0.59),
    2: (13.27, 4.51, 7.5, 7.53, 3.67, 6.25, 1.8, 0.56),
    3: (69.3, 6.13, 21.62, 0.54, 4.05, 11.07, 1.0, 0.44),
}

ASPHERES = {  # surface: K, A4, A6, A8
    13: (0.0, -1.01518e-03, -2.23928e-05, -4.02266e-06),
    14: (0.0, 1.85402e-05, -3.64816e-05, -2.82883e-06),
    21: (0.0, 1.20763e-03, -1.62921e-05, 4.7627e-07),
}  # fmt: skip


def rows(d5, d11, d17, d19, d21, d25):
    """Surfaces 1 to 25: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (24.835, 0.83, (1.801, 34.97)),  # 1
        (16.341, 3.0, (1.497, 81.54)),
        (76.979, 0.15, None),
        (21.495, 2.23, (1.497, 81.54)),
        (144.658, d5, None),  # 5
        (679.58, 0.4, (1.883, 40.76)),
        (5.895, 2.39, None),
        (-26.792, 0.4, (1.72916, 54.68)),
        (17.687, 0.2, None),
        (11.217, 1.13, (1.94595, 17.98)),  # 10
        (39.935, d11, None),
        (0.0, 0.66, None),  # 12: stop
        (6.045, 2.87, (1.58313, 59.38)),
        (-17.33, 0.73, None),
        (20.695, 0.4, (1.90366, 31.31)),  # 15
        (4.515, 2.76, (1.51633, 64.14)),
        (-7.253, d17, None),
        (-4.714, 0.4, (1.51633, 64.14)),
        (9.195, d19, None),
        (51.514, 2.17, (1.53071, 55.6)),  # 20
        (-6.371, d21, None),
        (0.0, 0.3, (1.51633, 64.14)),
        (0.0, 0.4, None),
        (0.0, 0.5, (1.51633, 64.14)),
        (0.0, d25, None),  # 25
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
