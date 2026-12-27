"""US8804249B2/example-9: zoom lens, 9 elements, 5.91 to 28.36 mm, f/2.58 to 4.03. RayOptics
0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 10

POSITIONS = {  # focal length, F-number, d3, d9, d15, d17
    1: (5.91, 2.58, 0.3, 18.0, 7.01, 3.6),
    2: (12.94, 3.29, 5.33, 6.19, 7.31, 7.57),
    3: (28.36, 4.03, 13.71, 1.0, 11.26, 8.87),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    6: (0.0, -1.81414e-05, -1.43485e-06, 2.68348e-08, -5.55413e-10),
    11: (0.0, -1.45898e-05, 3.03e-06, 5.19464e-07, 0.0),
    12: (0.0, 3.0016e-04, 5.34465e-06, 7.73346e-07, 0.0),
    16: (0.0, -1.48328e-04, 9.66244e-07, -1.64796e-08, 0.0),
}  # fmt: skip


def rows(d3, d9, d15, d17):
    """Surfaces 1 to 21: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (24.285, 0.7, (1.92286, 18.9)),  # 1
        (19.5, 3.08, (1.72916, 54.68)),
        (227.353, d3, None),
        (74.293, 0.5, (1.883, 40.76)),
        (7.402, 4.1, None),  # 5
        (-22.919, 0.4, (1.7432, 49.34)),
        (53.882, 0.2, None),
        (16.288, 1.4, (1.94595, 17.98)),
        (60.308, d9, None),
        (0.0, 0.1, None),  # 10: stop
        (8.262, 2.5, (1.7432, 49.29)),
        (-66.482, 0.1, None),
        (7.052, 1.49, (1.883, 40.76)),
        (17.757, 0.4, (1.92286, 20.88)),
        (4.803, d15, None),  # 15
        (12.667, 1.4, (1.52542, 55.78)),
        (107.953, d17, None),
        (0.0, 0.3, (1.51633, 64.14)),
        (0.0, 0.5, None),
        (0.0, 0.5, (1.51633, 64.14)),  # 20
        (0.0, 0.5, None),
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
