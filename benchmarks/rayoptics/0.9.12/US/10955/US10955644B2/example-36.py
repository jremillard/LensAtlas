"""US10955644B2/example-36: zoom lens, 22 elements, 153 to 391.99 mm, f/4.58. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 19

POSITIONS = {  # focal length, F-number, d5, d10, d19, d21, d24
    1: (153.0, 4.58, 20.45, 52.56, 4.2, 14.0, 18.97),
    2: (240.0, 4.58, 69.11, 35.75, 3.35, 10.99, 21.98),
    3: (391.99, 4.58, 100.81, 1.5, 9.9, 5.5, 27.47),
}

ASPHERES = {  # surface: K, A4, A6, A8
    20: (0.0, -1.75027e-06, 7.83521e-10, 3.81938e-12),
    21: (0.0, 9.1602e-07, 1.5653e-09, 1.31372e-12),
}  # fmt: skip


def rows(d5, d10, d19, d21, d24):
    """Surfaces 1 to 38: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (181.862, 8.85, (1.48749, 70.23)),  # 1
        (-865.008, 0.4, None),
        (137.609, 3.2, (1.72047, 34.71)),
        (85.184, 11.16, (1.43875, 94.66)),
        (390.122, d5, None),  # 5
        (259.552, 2.21, (1.48749, 70.23)),
        (42.628, 7.5, (1.84666, 23.78)),
        (55.583, 7.9, None),
        (-101.856, 1.8, (1.72916, 54.68)),
        (337.77, d10, None),  # 10
        (59.262, 7.05, (1.744, 44.78)),
        (-1026.946, 2.53, None),
        (38.888, 9.59, (1.497, 81.54)),
        (-147.546, 4.37, (1.734, 51.47)),
        (33.23, 2.29, None),  # 15
        (53.872, 2.0, (1.85478, 24.8)),
        (32.955, 6.12, (1.497, 81.54)),
        (144.445, 3.5, None),
        (0.0, d19, None),  # 19: stop
        (37.882, 9.34, (1.497, 81.54)),  # 20
        (-129.114, d21, None),
        (383.816, 1.72, (1.72916, 54.68)),
        (26.565, 2.01, (1.72, 46.02)),
        (32.352, d24, None),
        (80.605, 1.2, (1.8061, 33.27)),  # 25
        (33.27, 2.83, None),
        (32.833, 4.2, (1.51633, 64.14)),
        (-71.758, 3.0, None),
        (-360.577, 2.8, (1.85478, 24.8)),
        (-48.02, 1.0, (1.59282, 68.63)),  # 30
        (28.674, 5.34, None),
        (-84.373, 1.0, (1.7725, 49.6)),
        (46.556, 3.0, None),
        (58.135, 3.7, (1.673, 38.15)),
        (-404.506, 4.52, None),  # 35
        (46.593, 6.0, (1.738, 32.26)),
        (-29.142, 1.5, (1.8081, 22.76)),
        (-105.732, 26.75, None),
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
