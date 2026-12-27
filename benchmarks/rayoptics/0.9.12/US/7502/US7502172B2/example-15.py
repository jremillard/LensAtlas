"""US7502172B2/example-15: zoom lens, 9 elements, 6.5 to 18.54 mm, f/3.17 to 5.9. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7

POSITIONS = {  # focal length, F-number, d2, d11, d13
    1: (6.5, 3.17, 12.75, 2.4, 2.5),
    2: (10.93, 4.2, 6.03, 6.36, 2.31),
    3: (18.54, 5.9, 1.5, 12.39, 2.67),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (-4.739, -2.42892e-05, 5.931e-06, 1.06044e-07, -7.34218e-09),
    2: (-286.654, 4.03482e-04, -9.96697e-06, 1.21655e-06, -3.75453e-08),
    3: (-0.361, -7.83563e-04, -3.53928e-05, 0.0, 0.0),
    13: (-5.933, -8.36717e-04, -3.42841e-05, 2.37781e-06, -4.11212e-08),
    14: (-418.964, -2.41451e-03, -1.13925e-05, 2.20868e-06, 0.0),
}  # fmt: skip


def rows(d2, d11, d13):
    """Surfaces 1 to 19: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (-11.535, 0.92, (1.52542, 55.78)),  # 1
        (44.496, d2, None),
        (5.974, 1.43, (1.8061, 40.92)),
        (-9.711, 0.01, (1.56384, 60.67)),
        (-9.711, 0.95, (1.51633, 64.14)),  # 5
        (-21.069, 0.1, None),
        (0.0, 0.2, None),  # 7: stop
        (14.326, 1.13, (1.788, 47.37)),
        (-14.326, 0.01, (1.56384, 60.67)),
        (-14.326, 0.5, (1.80518, 25.42)),  # 10
        (3.669, d11, None),
        (61.202, 2.31, (1.52542, 55.78)),
        (-8.645, d13, None),
        (-41.658, 1.0, (1.52542, 55.78)),
        (-14.56, 0.13, None),  # 15
        (0.0, 0.4, (1.54771, 62.84)),
        (0.0, 0.2, None),
        (0.0, 0.5, (1.51633, 64.14)),
        (0.0, 0.37, None),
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
