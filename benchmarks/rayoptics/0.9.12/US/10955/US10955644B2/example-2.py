"""US10955644B2/example-2: zoom lens, 22 elements, 101.61 to 393.07 mm, f/4.58 to 5.78. RayOptics
0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 12

POSITIONS = {  # focal length, F-number, d5, d11, d19, d22, d24
    1: (101.61, 4.58, 27.7, 67.83, 8.09, 16.6, 3.83),
    2: (200.18, 5.15, 62.3, 33.24, 9.86, 11.48, 7.17),
    3: (393.07, 5.78, 93.09, 2.44, 1.89, 20.71, 5.92),
}

ASPHERES = {  # surface: K, A4, A6, A8
    13: (0.0, -2.08583e-06, 4.45329e-09, 1.53138e-12),
    14: (0.0, 6.40441e-06, 5.28792e-09, 2.00163e-12),
    22: (-1.014, 3.75206e-06, -8.15545e-10, 0.0),
}  # fmt: skip


def rows(d5, d11, d19, d22, d24):
    """Surfaces 1 to 37: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (111.721, 8.52, (1.48749, 70.23)),  # 1
        (2761.774, 0.2, None),
        (109.671, 2.74, (1.65412, 39.68)),
        (58.341, 12.39, (1.43875, 94.66)),
        (532.867, d5, None),  # 5
        (-1399.873, 2.64, (1.85478, 24.8)),
        (-80.384, 1.6, (1.48749, 70.23)),
        (37.086, 2.51, (1.8061, 33.27)),
        (50.402, 3.5, None),
        (-77.132, 1.5, (1.83481, 42.71)),  # 10
        (111.28, d11, None),
        (0.0, 1.8, None),  # 12: stop
        (37.402, 6.39, (1.497, 81.54)),
        (-219.288, 2.33, None),
        (127.887, 1.5, (1.76182, 26.52)),  # 15
        (45.105, 5.35, (1.497, 81.54)),
        (-122.323, 0.32, None),
        (116.003, 3.93, (1.497, 81.54)),
        (-58.952, d19, None),
        (-884.227, 2.18, (1.92286, 18.9)),  # 20
        (-88.666, 1.3, (1.7432, 49.29)),
        (33.44, d22, None),
        (56.69, 1.4, (1.8042, 46.5)),
        (27.944, d24, None),
        (134.078, 3.28, (1.43875, 94.66)),  # 25
        (-33.18, 9.94, None),
        (120.362, 2.45, (1.92286, 20.88)),
        (-122.423, 0.9, (1.59282, 68.63)),
        (20.413, 7.55, None),
        (-28.974, 0.9, (1.7725, 49.6)),  # 30
        (-245.135, 1.94, None),
        (48.912, 4.86, (1.6398, 34.46)),
        (-31.932, 1.3, (1.92286, 20.88)),
        (-94.105, 0.3, None),
        (141.087, 5.54, (1.59551, 39.24)),  # 35
        (-23.829, 1.3, (1.92286, 20.88)),
        (-33.58, 28.25, None),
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
