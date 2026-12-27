"""US8446512B2/example-4: zoom lens, 7 elements, 14.28 to 41.13 mm, f/3.83 to 6.83. RayOptics
0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7

POSITIONS = {  # focal length, F-number, d6, d11, d13
    1: (14.28, 3.83, 23.09, 3.22, 6.94),
    2: (29.99, 5.64, 7.47, 9.69, 14.35),
    3: (41.13, 6.83, 3.19, 14.78, 17.06),
}

ASPHERES = {  # surface: K, A4, A6
    8: (-0.642, 5.60665e-05, 0.0),
    11: (2.252, 3.67221e-05, 7.06337e-07),
    13: (0.0, 4.98525e-05, -5.04103e-07),
}  # fmt: skip


def rows(d6, d11, d13):
    """Surfaces 1 to 17: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (35.0, 1.0, (1.816, 46.62)),  # 1
        (11.697, 4.5, None),
        (-43.354, 1.0, (1.741, 52.64)),
        (50.433, 0.3, None),
        (22.683, 2.7, (1.84666, 23.78)),  # 5
        (134.218, d6, None),
        (0.0, 1.0, None),  # 7: stop
        (9.305, 5.0, (1.59201, 67.02)),
        (-36.634, 0.3, None),
        (19.483, 1.82, (2.00178, 19.32)),  # 10
        (11.362, d11, None),
        (-514.099, 1.0, (1.52542, 55.78)),
        (19.085, d13, None),
        (-197.75, 3.71, (1.7432, 49.34)),
        (-26.474, 12.64, None),  # 15
        (0.0, 2.66, (1.51633, 64.14)),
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
