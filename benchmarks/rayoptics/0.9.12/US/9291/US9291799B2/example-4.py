"""US9291799B2/example-4: zoom lens, 9 elements, 3.41 to 9.71 mm, f/2.42 to 4.6. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7

POSITIONS = {  # focal length, F-number, d6, d14, d18
    1: (3.41, 2.42, 7.21, 1.86, 1.27),
    2: (5.73, 3.41, 4.09, 0.92, 5.33),
    3: (9.71, 4.6, 0.75, 2.5, 7.09),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    2: (-0.432, -1.16535e-03, 3.93914e-05, -5.88806e-06, 0.0),
    8: (-1.875, 1.60384e-03, -6.53111e-06, -1.65869e-05, 1.25589e-06),
    9: (4.366, 1.95308e-04, -3.13082e-05, -1.26102e-05, 1.20565e-06),
    13: (0.0, -5.37169e-04, 2.51737e-05, 0.0, 0.0),
    14: (-5.0, -4.01184e-05, 1.19704e-04, 0.0, 0.0),
    16: (0.0, 8.99287e-03, -1.2803e-03, 0.0, 0.0),
    17: (0.0, 6.93301e-03, -9.33535e-04, 0.0, 0.0),
    19: (0.0, -2.91744e-03, 1e-04, 0.0, 0.0),
    20: (0.0, 9.08723e-05, -1.68958e-05, 0.0, 0.0),
}  # fmt: skip


def rows(d6, d14, d18):
    """Surfaces 1 to 22: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (200.0, 0.4, (1.72903, 54.04)),  # 1
        (3.375, 1.22, None),
        (0.0, 4.7, (1.883, 40.8)),
        (0.0, 0.18, None),
        (8.4, 0.8, (1.94595, 17.98)),  # 5
        (11.572, d6, None),
        (0.0, -0.5, None),  # 7: stop
        (4.397, 1.39, (1.62263, 58.16)),
        (-31.947, 0.5, None),
        (4.473, 1.01, (1.497, 81.54)),  # 10
        (29.847, 0.4, (2.001, 29.13)),
        (3.31, 0.29, None),
        (5.543, 1.17, (1.53367, 55.82)),
        (-8.711, d14, None),
        (58.308, 1.16, (1.53367, 55.82)),  # 15
        (4.332, 0.16, None),
        (4.986, 0.54, (1.63493, 23.9)),
        (6.609, d18, None),
        (8.95, 0.9, (1.53367, 55.82)),
        (-14.641, 0.3, None),  # 20
        (0.0, 0.3, (1.51633, 64.14)),
        (0.0, 0.7, None),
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
