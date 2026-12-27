"""US8953252B2/example-7: zoom lens, 8 elements, 4.5 to 20.73 mm, f/3.46 to 6.55. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 11

POSITIONS = {  # focal length, F-number, d4, d10, d15, d17
    1: (4.5, 3.46, 0.3, 10.34, 3.52, 3.9),
    2: (12.44, 5.59, 5.27, 4.09, 12.1, 2.24),
    3: (34.69, 6.43, 16.17, 0.1, 14.84, 3.0),
    4: (7.91, 4.79, 0.73, 6.04, 9.29, 2.47),
    5: (20.73, 6.55, 10.21, 2.34, 15.35, 1.73),
}

ASPHERES = {  # surface: K, A4, A6, A8
    7: (0.0, -1.36646e-04, -1.19412e-07, 9.10502e-07),
    10: (0.0, -6.64177e-04, 0.0, 0.0),
    12: (0.0, -2.47291e-03, -3.21799e-04, 0.0),
    15: (0.0, 2.16273e-03, 0.0, 0.0),
    17: (0.0, 6.25013e-04, -1.35133e-05, 0.0),
}  # fmt: skip


def rows(d4, d10, d15, d17):
    """Surfaces 1 to 21: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (17.785, 0.7, (1.60687, 27.03)),  # 1
        (11.048, 0.1, None),
        (11.392, 2.86, (1.53071, 55.69)),
        (-147.05, d4, None),
        (-74.842, 0.29, (1.788, 47.37)),  # 5
        (5.148, 1.6, None),
        (43.03, 0.6, (1.53071, 55.69)),
        (6.135, 0.1, None),
        (6.367, 1.67, (1.63493, 23.9)),
        (35.969, d10, None),  # 10
        (0.0, 0.2, None),  # 11: stop
        (3.262, 1.38, (1.58313, 59.38)),
        (-17.027, 0.1, None),
        (6.328, 0.7, (1.63493, 23.9)),
        (2.607, d15, None),  # 15
        (-139.578, 1.25, (1.53071, 55.69)),
        (-9.547, d17, None),
        (0.0, 0.3, (1.51633, 64.14)),
        (0.0, 0.4, None),
        (0.0, 0.5, (1.51633, 64.14)),  # 20
        (0.0, 0.53, None),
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
