"""US7995283B2/embodiment-3: projection lens, 14 elements, 20 to 24 mm, f/4.03 to 4.39. RayOptics
0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 14

POSITIONS = {  # focal length, F-number, d7, d14, d21, d27
    1: (20, 4.03, 9.9, 7.17, 1.82, 52.82),
    2: (22, 4.21, 7.01, 6.12, 2.18, 56.39),
    3: (24, 4.39, 4.86, 4.66, 2.62, 59.56),
}

ASPHERES = {  # surface: conic constant, A4, A6, A8, A10
    4: (-0.597928, -9.56083e-06, -5.27977e-09, -5.43339e-12, -2.31023e-14),
    27: (0.0, 1.2983e-05, 9.9841e-09, 2.65587e-11, -3.51774e-14),
}  # fmt: skip


def rows(d7, d14, d21, d27):
    """Surfaces 1 to 27: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (48.323, 3.2, (1.94087, 17.4)),  # 1
        (30.415, 7.48, None),
        (55.054, 3.5, (1.58313, 59.4)),
        (17.571, 8.79, None),
        (72.184, 5.78, (1.69895, 30.1)),  # 5
        (-138.453, 1.8, (1.497, 81.5)),
        (19.237, d7, None),
        (133.204, 2.86, (1.78472, 25.7)),
        (-66.568, 1.64, None),
        (-30.338, 1.2, (1.60311, 60.6)),  # 10
        (40.136, 0.2, None),
        (24.159, 4.37, (1.56732, 42.8)),
        (-44.037, 9.14, None),
        (0.0, d14, None),  # 14: stop
        (-16.186, 1.0, (1.83481, 42.7)),  # 15
        (-24.701, 0.2, None),
        (21.486, 3.42, (1.5927, 35.3)),
        (-80.316, 0.2, None),
        (89.52, 1.0, (1.834, 37.2)),
        (14.391, 8.01, (1.497, 81.5)),  # 20
        (-20.31, d21, None),
        (-16.472, 1.2, (1.834, 37.2)),
        (-188.001, 0.15, None),
        (99.654, 8.11, (1.497, 81.5)),
        (-23.654, 0.15, None),  # 25
        (-143.782, 5.0, (1.58313, 59.4)),
        (-36.236, d27, None),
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
