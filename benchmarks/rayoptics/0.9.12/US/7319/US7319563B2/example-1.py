"""US7319563B2/example-1: zoom lens, 6 elements, 5.96 to 17.33 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 4

POSITIONS = {  # focal length, F-number, d4, d9, d11, d13; F/4 is assumed, no result depends on it
    1: (5.96, 4.0, 16.617, 3.623, 3.693, 0.621675),
    2: (10.05, 4.0, 6.29, 7.346, 3.809, 0.615597),
    3: (17.33, 4.0, 1.446, 15.861, 2.014, 0.584442),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    2: (-0.977657, 2.28982e-04, 5.23582e-06, -1.4091e-07, 1.75832e-09, 0.0, 0.0),
    6: (-0.800021, 6.95507e-04, 5.28765e-05, -8.58817e-06, 5.02626e-07, 0.0, 0.0),
    9: (0.0, 3.02252e-03, 4.4849e-04, -6.9534e-05, 9.47521e-06, 0.0, 0.0),
    10: (0.0, -2.64986e-04, 3.68409e-05, -6.13395e-06, 4.94345e-07, -2.2063e-08, 4.04724e-10),
    11: (0.0, -3.99524e-05, -1.19838e-05, 0.0, 0.0, 0.0, 0.0),
}  # fmt: skip


def rows(d4, d9, d11, d13):
    """Surfaces 1 to 13: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (49.16, 1.5, (1.80431, 40.9)),  # 1
        (5.848, 1.5, None),
        (9.403, 1.8, (1.84666, 23.8)),
        (26.468, d4, None),  # 4: stop
        (0.0, 0.9, None),  # 5
        (4.968, 2.35, (1.80431, 40.9)),
        (-5.46, 0.5, (1.71736, 29.5)),
        (4.002, 0.9, (1.66547, 55.2)),
        (5.329, d9, None),
        (16.627, 1.35, (1.66547, 55.2)),  # 10
        (-41.093, d11, None),
        (0.0, 2.04, (1.5168, 64.2)),
        (0.0, d13, None),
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
