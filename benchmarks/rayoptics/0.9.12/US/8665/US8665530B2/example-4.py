"""US8665530B2/example-4: zoom lens, 10 elements, 6.29 to 13.84 mm, f/3.41 to 4.58. RayOptics
0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 15

POSITIONS = {  # focal length, F-number, d7, d12, d15, d19, d21, d26
    1: (6.29, 3.41, 0.3, 5.44, 4.13, 4.38, 2.09, 0.823902),
    2: (10.64, 4.28, 2.5, 3.25, 2.02, 3.82, 4.76, 0.785901),
    3: (18.0, 4.62, 5.44, 0.3, 1.2, 3.37, 6.03, 0.861747),
    4: (8.18, 3.77, 1.52, 4.23, 3.22, 4.22, 3.17, 0.793554),
    5: (13.84, 4.58, 3.81, 1.93, 1.33, 3.82, 5.45, 0.776092),
}

ASPHERES = {  # surface: K, A4, A6, A8
    6: (-1.548, -2.61396e-05, -1.27932e-06, 1.94027e-08),
    13: (0.0, -8.81824e-05, -1.41002e-05, 0.0),
    16: (-0.992, -1.17964e-04, 3.03532e-05, 0.0),
    17: (-5.0, 8.05435e-04, 0.0, 0.0),
    20: (0.0, -6.92507e-05, 0.0, 0.0),
    21: (0.0, -1.65965e-04, 2.64891e-05, 2.17819e-06),
    22: (0.0, 7.75246e-04, 3.31851e-05, 0.0),
    23: (0.0, 2.23602e-03, 0.0, 0.0),
}  # fmt: skip


def rows(d7, d12, d15, d19, d21, d26):
    """Surfaces 1 to 26: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (0.0, 0.0, None),  # 1
        (189.831, 0.7, (1.92286, 20.88)),
        (10.344, 1.26, None),
        (0.0, 7.28, (1.84666, 23.78)),
        (0.0, 0.2, None),  # 5
        (11.133, 1.77, (1.77377, 47.17)),
        (-17.292, d7, None),
        (-19.873, 0.5, (1.883, 40.76)),
        (14.012, 0.51, None),
        (-32.112, 0.5, (1.804, 46.57)),  # 10
        (8.075, 1.16, (1.94595, 17.98)),
        (29.464, d12, None),
        (12.769, 0.9, (1.55332, 71.68)),
        (0.0, 0.4, None),
        (0.0, d15, None),  # 15: stop
        (4.805, 2.47, (1.61881, 63.85)),
        (-7.75, 0.61, None),
        (15.485, 0.51, (1.84666, 23.78)),
        (3.9, d19, None),
        (51.356, 0.6, (1.63493, 23.9)),  # 20
        (7.451, d21, None),
        (68.32, 1.78, (1.63493, 23.9)),
        (-8.864, 0.0, None),
        (0.0, 0.3, None),
        (0.0, 0.5, (1.51633, 64.14)),  # 25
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
