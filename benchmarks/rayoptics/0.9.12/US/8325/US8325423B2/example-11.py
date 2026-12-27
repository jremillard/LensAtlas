"""US8325423B2/example-11: zoom lens, 11 elements, 6.07 to 18.78 mm, f/1.85 to 2.4. RayOptics
0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 10

POSITIONS = {  # focal length, F-number, d3, d9, d19, d21
    1: (6.07, 1.85, 0.71, 21.11, 5.03, 3.5),
    2: (12.73, 2.16, 7.96, 6.03, 7.7, 5.51),
    3: (23.51, 2.59, 16.17, 1.2, 13.98, 4.26),
    4: (8.23, 1.95, 3.45, 13.39, 5.54, 4.52),
    5: (18.78, 2.4, 12.76, 1.91, 10.81, 5.76),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    6: (0.0, -1.59918e-04, 2.84008e-06, -4.46572e-08, 8.52526e-11),
    7: (0.0, -3.00603e-04, 2.98377e-06, -7.14642e-08, 3.51419e-10),
    11: (0.0, 3.05204e-06, -4.79667e-07, -5.23699e-09, 0.0),
    12: (0.0, 8.81792e-05, -7.5538e-07, 0.0, 0.0),
    19: (0.0, 6.29657e-05, 1.43686e-07, -3.38587e-08, 0.0),
    20: (0.0, -1.25621e-05, 3.85445e-07, -5.46258e-09, 0.0),
}  # fmt: skip


def rows(d3, d9, d19, d21):
    """Surfaces 1 to 25: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (32.422, 1.0, (1.94595, 17.98)),  # 1
        (24.982, 3.65, (1.816, 46.62)),
        (173.616, d3, None),
        (85.877, 1.0, (1.883, 40.76)),
        (8.673, 3.97, None),  # 5
        (307.488, 0.8, (1.58313, 59.38)),
        (14.178, 2.64, None),
        (24.905, 1.63, (1.92286, 20.88)),
        (243.771, d9, None),
        (0.0, 0.5, None),  # 10: stop
        (14.962, 2.07, (1.85135, 40.1)),
        (-65.687, 0.0, None),
        (0.0, 0.1, None),
        (6.929, 2.69, (1.497, 81.54)),
        (18.683, 0.59, (1.80518, 25.42)),  # 15
        (5.804, 1.78, None),
        (-22.605, 0.73, (1.92286, 20.88)),
        (-1284.735, 2.24, (1.58313, 59.38)),
        (-10.215, d19, None),
        (11.801, 2.62, (1.497, 81.54)),  # 20
        (107.003, d21, None),
        (0.0, 0.5, (1.54771, 62.84)),
        (0.0, 0.5, None),
        (0.0, 0.5, (1.51633, 64.14)),
        (0.0, 1.01, None),  # 25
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
