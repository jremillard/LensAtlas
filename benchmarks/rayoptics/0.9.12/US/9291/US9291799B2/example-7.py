"""US9291799B2/example-7: zoom lens, 9 elements, 3.35 to 9.55 mm, f/2.46 to 4.76. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7

POSITIONS = {  # focal length, F-number, d6, d14, d18
    1: (3.35, 2.46, 7.52, 2.14, 1.5),
    2: (5.66, 3.48, 4.14, 0.98, 6.04),
    3: (9.55, 4.76, 0.55, 2.18, 8.43),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (0.0, 7.27861e-04, -2.637e-05, 0.0, 0.0),
    2: (-0.195, -1.18954e-03, 6.42509e-05, -1.77626e-05, 0.0),
    8: (-5.0, 6.48812e-03, -4.82578e-04, 2.00255e-06, 2.42127e-06),
    9: (-4.166, 3.2828e-04, 2.34135e-04, -8.13475e-05, 7.76079e-06),
    13: (0.0, 1.56489e-03, 6.93389e-04, 0.0, 0.0),
    14: (-5.0, 7.8478e-04, 8.29918e-04, 0.0, 0.0),
    15: (0.0, -1.36831e-03, 1.03344e-03, 0.0, 0.0),
    16: (0.0, 1.25828e-03, 9.96955e-04, 0.0, 0.0),
    17: (0.0, 2.49605e-03, -1.4566e-06, 0.0, 0.0),
    18: (0.0, 5.3175e-04, -3.33403e-04, 8.25086e-05, 0.0),
    19: (0.0, -1.04881e-03, -4.63631e-05, 3.84133e-05, 0.0),
    20: (0.0, 5e-04, 1e-04, 3.04143e-05, 0.0),
}  # fmt: skip


def rows(d6, d14, d18):
    """Surfaces 1 to 22: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (-149.587, 0.4, (1.7432, 49.29)),  # 1
        (3.518, 1.23, None),
        (0.0, 4.7, (1.91082, 35.25)),
        (0.0, 0.5, None),
        (9.528, 1.1, (1.94595, 17.98)),  # 5
        (14.619, d6, None),
        (0.0, -0.3, None),  # 7: stop
        (4.199, 1.47, (1.4971, 81.56)),
        (-18.863, 0.29, None),
        (3.792, 0.75, (1.497, 81.54)),  # 10
        (5.339, 0.4, (1.84666, 23.78)),
        (3.019, 0.83, None),
        (72.066, 0.73, (1.51633, 64.06)),
        (-7.065, d14, None),
        (-17.039, 0.82, (1.53071, 55.69)),  # 15
        (-4.356, 0.28, None),
        (-4.131, 0.4, (1.53071, 55.69)),
        (12.08, d18, None),
        (15.748, 1.04, (1.53071, 55.69)),
        (-8.596, 0.4, None),  # 20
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
