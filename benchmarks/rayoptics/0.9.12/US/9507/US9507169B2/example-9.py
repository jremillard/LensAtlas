"""US9507169B2/example-9: zoom lens, 15 elements, 72.1 to 203.58 mm, f/4.12. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 13

POSITIONS = {  # focal length, F-number, d5, d10, d18, d20
    1: (72.1, 4.12, 1.5, 22.338, 17.948, 12.22),
    2: (120.03, 4.12, 47.492, 16.29, 12.089, 18.078),
    3: (203.58, 4.12, 77.338, 1.5, 2.498, 27.669),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    17: (0.0, -8.2062e-06, -2.7516e-08, 1.5458e-10, 2.765e-13),
    18: (0.0, 4.5179e-06, -3.2091e-08, 1.7045e-10, 1.6525e-13),
    19: (0.0, -1.1842e-06, 3.2272e-08, 1.6678e-11, -2.0119e-12),
    20: (0.0, -3.6053e-06, 2.6782e-08, 1.7304e-10, -3.1306e-12),
}  # fmt: skip


def rows(d5, d10, d18, d20):
    """Surfaces 1 to 29: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (173.721, 3.461, (1.7433, 49.22)),  # 1
        (-1601.2, 0.2, None),
        (131.511, 1.5, (1.6477, 33.84)),
        (55.998, 6.453, (1.497, 81.61)),
        (985.677, d5, None),  # 5
        (167.987, 1.0, (1.9108, 35.25)),
        (17.351, 4.043, (1.9212, 23.96)),
        (56.995, 1.875, None),
        (-67.89, 1.0, (1.9108, 35.25)),
        (2048.78, d10, None),  # 10
        (36.71, 3.312, (1.8061, 33.27)),
        (927.577, 3.317, None),
        (0.0, 2.258, None),  # 13: stop
        (28.916, 4.607, (1.497, 81.61)),
        (-49.194, 1.0, (1.9037, 31.31)),  # 15
        (34.308, 2.09, None),
        (35.491, 4.271, (1.4971, 81.56)),
        (-39.801, d18, None),
        (6078.59, 1.0, (1.4971, 81.56)),
        (36.992, d20, None),  # 20
        (-148.25, 3.118, (1.5481, 45.82)),
        (-24.206, 5.641, None),
        (-19.741, 1.2, (1.9537, 32.32)),
        (-38.602, 3.73, None),
        (-17.269, 1.5, (1.4875, 70.44)),  # 25
        (170.496, 3.92, (1.8467, 23.78)),
        (-36.962, 12.5, None),
        (0.0, 2.0, (1.5168, 64.2)),
        (0.0, 1.0, None),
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
