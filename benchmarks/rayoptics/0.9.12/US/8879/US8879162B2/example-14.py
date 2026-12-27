"""US8879162B2/example-14: zoom lens, 7 elements, 4.83 to 18.54 mm, f/2.98 to 6.68. RayOptics
0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5

POSITIONS = {  # focal length, F-number, d4, d10, d12
    1: (4.83, 2.98, 11.35, 2.54, 2.9),
    2: (9.2, 4.23, 4.86, 7.88, 2.3),
    3: (18.54, 6.68, 0.75, 17.41, 2.44),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (0.0, 2.64486e-04, -7.05526e-06, 5.10694e-08, 0.0),
    2: (-0.451, 2.16472e-04, 2.39148e-05, -8.64867e-07, 0.0),
    3: (0.0, -7.91934e-04, 0.0, 0.0, 0.0),
    4: (0.0, -1.10785e-03, 5.66915e-06, -3.64211e-07, 5.11188e-09),
    6: (-0.119, -1.14825e-03, -4.23706e-05, 7.51943e-06, 0.0),
    7: (0.0, 8.56046e-04, -4.09873e-05, 1.01861e-05, 0.0),
    12: (0.0, 8.54774e-04, -2.24206e-05, 6.69265e-07, -6.99386e-10),
    13: (0.0, -3.35382e-04, -5.07959e-05, 2.19598e-06, 0.0),
}  # fmt: skip


def rows(d4, d10, d12):
    """Surfaces 1 to 16: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (-26.334, 0.97, (1.5311, 55.91)),  # 1
        (4.934, 1.37, None),
        (7.582, 1.43, (1.63493, 23.9)),
        (13.33, d4, None),
        (0.0, 0.7, None),  # 5: stop
        (4.384, 1.35, (1.58313, 59.46)),
        (-13.102, 0.1, None),
        (7.153, 1.42, (1.58313, 59.38)),
        (-12.442, 0.41, (1.64769, 33.79)),
        (3.061, d10, None),  # 10
        (-53.307, 1.7, (1.5311, 55.91)),
        (-7.094, d12, None),
        (-20.0, 0.6, (1.5311, 55.91)),
        (-20.0, 0.8, None),
        (0.0, 0.5, (1.51633, 64.14)),  # 15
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
