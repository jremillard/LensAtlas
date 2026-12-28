"""US9563043B2/example-1: zoom lens, 13 elements, 6.17 to 41.54 mm, f/2 to 4.1. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 12

POSITIONS = {  # focal length, F-number, d5, d11, d20, d22, d28
    1: (6.17, 2.0, 0.46, 19.07, 3.7, 5.53, 0.436863),
    2: (16.0, 3.1, 10.95, 5.98, 5.51, 10.09, 0.485608),
    3: (41.54, 4.1, 21.98, 2.02, 19.07, 5.77, 0.586234),
}

ASPHERES = {  # surface: K, A4, A6
    6: (0.0, -7.104e-05, 2.104e-07),
    7: (-0.6559, 8.035e-05, 0.0),
    13: (-0.0276, -7.996e-05, 0.0),
    14: (0.0, 1.092e-04, 0.0),
    24: (0.0, 3.729e-04, -7.079e-06),
}  # fmt: skip


def rows(d5, d11, d20, d22, d28):
    """Surfaces 1 to 28: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (40.0406, 1.0, (1.84666, 23.8)),  # 1
        (28.1663, 3.2, (1.603, 65.4)),
        (95.7899, 0.1, None),
        (27.917, 2.8, (1.59319, 67.9)),
        (95.781, d5, None),  # 5
        (48.205, 1.1, (1.85135, 40.1)),
        (5.9983, 5.2, None),
        (-18.5, 0.9, (1.603, 65.4)),
        (59.7963, 0.1, None),
        (20.4465, 1.9, (1.92286, 20.9)),  # 10
        (-459.923, d11, None),
        (0.0, 0.7, None),  # 12: stop
        (10.1948, 2.55, (1.6935, 53.2)),
        (-35.4141, 0.5, None),
        (9.1807, 2.0, (1.603, 65.4)),  # 15
        (132.3288, 0.6, (1.74951, 35.3)),
        (6.8378, 1.35, None),
        (-31.9343, 0.6, (1.74951, 35.3)),
        (7.5503, 2.6, (1.48749, 70.3)),
        (-10.2389, d20, None),  # 20
        (13.7079, 2.1, (1.49782, 82.6)),
        (104.3223, d22, None),
        (-167.65, 1.2, (1.53153, 56)),
        (-33.3219, 0.5, None),
        (0.0, 0.5, (1.5168, 63.9)),  # 25
        (0.0, 0.5, None),
        (0.0, 0.5, (1.5168, 63.9)),
        (0.0, d28, None),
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
    out[f"bf_{position}"] = first_order(lens).bfl
print(json.dumps(out))
