"""US8879162B2/example-1: zoom lens, 6 elements, 4.9 to 18.76 mm, f/2.95 to 6.64. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5

POSITIONS = {  # focal length, F-number, d4, d10, d12
    1: (4.9, 2.95, 10.85, 2.47, 3.78),
    2: (9.34, 4.17, 4.56, 7.94, 3.28),
    3: (18.76, 6.64, 0.75, 17.9, 3.26),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    1: (0.0, 1.3601e-03, -4.6192e-05, 7.502e-07, -4.8879e-09, 0.0),
    2: (-0.026, 3.8234e-04, 5.7961e-05, -3.9982e-06, 0.0, 0.0),
    3: (0.0, -1.1955e-03, 0.0, 0.0, 0.0, 0.0),
    4: (0.0, -1.1511e-03, -2.5454e-05, 1.4556e-06, -2.0994e-08, 0.0),
    6: (0.0, -1.5789e-03, -5.2949e-05, 5.5816e-08, -1.2858e-07, 5.3006e-08),
    7: (0.0, 9.3538e-04, -4.6631e-05, 6.2867e-06, 0.0, 0.0),
    12: (0.0, 7.0716e-04, -1.327e-05, 3.9541e-07, -3.9669e-09, 0.0),
}  # fmt: skip


def rows(d4, d10, d12):
    """Surfaces 1 to 16: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (-16.345, 0.93, (1.53071, 55.69)),  # 1
        (5.151, 1.33, None),
        (7.164, 1.44, (1.63493, 23.9)),
        (12.958, d4, None),
        (0.0, 0.74, None),  # 5: stop
        (4.125, 1.35, (1.58313, 59.46)),
        (-12.794, 0.1, None),
        (7.081, 1.21, (1.58313, 59.38)),
        (-14.51, 0.4, (1.64769, 33.79)),
        (2.942, d10, None),  # 10
        (-37.664, 1.53, (1.53071, 55.69)),
        (-7.566, d12, None),
        (0.0, 0.3, (1.51633, 64.14)),
        (0.0, 0.5, None),
        (0.0, 0.5, (1.51633, 64.14)),  # 15
        (0.0, 0.4, None),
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
