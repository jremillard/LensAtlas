"""US8922699B2/embodiment-4: zoom lens, 16 elements, 18.55 to 101.75 mm, f/3.58 to 4.1. RayOptics
0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 14

POSITIONS = {  # focal length, F-number, d5, d13, d22, d25
    1: (18.55, 3.58, 1.2, 32.338, 1.005, 15.773),
    2: (43.48, 3.9, 18.322, 15.215, 5.226, 11.552),
    3: (101.75, 4.1, 30.738, 2.8, 8.768, 8.009),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    15: (0.0, -1.26807e-05, 1.46574e-09, -1.1182e-10, -2.44079e-13),
    16: (0.0, 3.18362e-05, -3.28129e-08, 0.0, 0.0),
    17: (0.0, -5.54291e-06, -4.94157e-08, 1.24417e-10, 1.53306e-12),
    25: (0.0, 8.49625e-07, -3.3344e-07, 5.4319e-09, -4.75194e-11),
}  # fmt: skip


def rows(d5, d13, d22, d25):
    """Surfaces 1 to 31: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (93.092, 1.5, (1.84666, 23.8)),  # 1
        (52.6581, 9.935, (1.59282, 68.6)),
        (-1003.1742, 0.3, None),
        (46.4567, 5.793, (1.72916, 54.7)),
        (142.2925, d5, None),  # 5
        (162.6299, 1.1, (2.001, 29.1)),
        (15.2134, 5.717, None),
        (-38.8318, 0.8, (1.881, 40.1)),
        (63.4078, 0.5, None),
        (31.7217, 4.033, (1.92286, 20.9)),  # 10
        (-36.254, 0.5, None),
        (-27.3546, 0.8, (1.7725, 49.6)),
        (200.5999, d13, None),
        (0.0, 1.2, None),  # 14: stop
        (18.9809, 3.373, (1.58313, 59.5)),  # 15
        (-113.199, 2.0, None),
        (47.1293, 3.251, (1.59201, 67)),
        (-30.0321, 0.8, (1.72825, 28.3)),
        (-66.9897, 0.5, None),
        (34.1161, 0.8, (1.91082, 35.3)),  # 20
        (12.3129, 4.262, (1.48749, 70.5)),
        (-30.0706, d22, None),
        (154.0318, 2.688, (1.84666, 23.8)),
        (-20.1766, 0.8, (1.85135, 40.1)),
        (16.6588, d25, None),  # 25
        (198.0106, 4.858, (1.497, 81.6)),
        (-20.1735, 0.8, None),
        (-16.8842, 1.1, (1.92286, 20.9)),
        (-24.6555, 13.276, None),
        (0.0, 2.0, (1.5168, 64.2)),  # 30
        (0.0, 2.0, None),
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
