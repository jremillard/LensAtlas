"""US8526121B2/example-1: zoom lens, 14 elements, 3.52 to 34.66 mm, f/1.85 to 2.88. RayOptics
0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 18

POSITIONS = {  # focal length, F-number, d9, d17, d18, d24, d27
    1: (3.52, 1.85, 0.59, 26.53, 8.09, 2.0, 5.91),
    2: (15.88, 2.61, 18.44, 8.68, 2.25, 3.82, 9.93),
    3: (34.66, 2.88, 24.8, 2.32, 2.03, 4.5, 9.46),
}

ASPHERES = {  # surface: K, A4, A6, A8
    19: (-0.689675, -7.92673e-06, 1.10342e-07, -1.26501e-09),
    23: (-1.03383, -2.31662e-05, 0.0, 0.0),
}  # fmt: skip


def rows(d9, d17, d18, d24, d27):
    """Surfaces 1 to 29: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (-380.702, 1.35, (1.90366, 31.3)),  # 1
        (38.575, 3.15, None),
        (115.168, 3.13, (1.72916, 54.7)),
        (-188.992, 0.18, None),
        (78.282, 1.35, (1.72825, 28.5)),  # 5
        (31.108, 5.13, (1.83481, 42.7)),
        (-601.451, 0.18, None),
        (30.855, 4.04, (1.72916, 54.7)),
        (-1814.505, d9, None),
        (211.256, 0.7, (1.90366, 31.3)),  # 10
        (6.994, 2.38, None),
        (-356.214, 0.6, (1.92286, 18.9)),
        (29.264, 1.63, None),
        (-12.821, 0.6, (1.883, 40.8)),
        (3087.761, 0.2, None),  # 15
        (33.849, 2.4, (1.92286, 18.9)),
        (-16.448, d17, None),
        (0.0, d18, None),  # 18: stop
        (10.785, 2.82, (1.58313, 59.4)),
        (-1000.0, 6.35, None),  # 20
        (31.263, 0.6, (1.84666, 23.9)),
        (9.92, 0.6, None),
        (19.406, 2.05, (1.58313, 59.4)),
        (-101.225, d24, None),
        (10.346, 3.5, (1.51633, 64.1)),  # 25
        (-11.86, 0.89, (1.84666, 23.9)),
        (-27.227, d27, None),
        (0.0, 0.5, (1.544, 60)),
        (0.0, 2.87, None),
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
