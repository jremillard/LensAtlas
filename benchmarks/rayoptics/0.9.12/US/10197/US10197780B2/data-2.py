"""US10197780B2/data-2: zoom lens, 18 elements, 11.15 to 217.27 mm, f/4.12 to 4.84. RayOptics
0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 16

POSITIONS = {  # focal length, F-number, d7, d13, d15, d25, d28
    1: (11.15, 4.12, 0.95, 8.94, 37.01, 0.49, 17.99),
    2: (55.61, 4.63, 25.36, 9.37, 12.17, 13.37, 5.11),
    3: (217.27, 4.84, 35.82, 8.97, 2.11, 11.29, 7.19),
}

ASPHERES = {  # surface: K, A4, A6, A8
    10: (-1.53964, -1.42098e-05, -1.39049e-07, -1.91171e-09),
    11: (7.04768, -8.74385e-05, -2.03199e-07, -1.83212e-09),
    17: (-0.696897, 1.17324e-05, 5.1131e-08, 3.00329e-10),
    18: (-8966.88, 5.22479e-05, -8.08572e-08, -5.23661e-11),
}  # fmt: skip


def rows(d7, d13, d15, d25, d28):
    """Surfaces 1 to 35: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (134.907, 2.0, (1.9165, 31.6)),  # 1
        (56.01, 8.82, (1.497, 81.5)),
        (-339.631, 0.17, None),
        (52.073, 5.63, (1.497, 81.5)),
        (390.752, 0.17, None),  # 5
        (41.702, 4.74, (1.53775, 74.7)),
        (120.887, d7, None),
        (259.396, 0.9, (1.83481, 42.7)),
        (10.961, 7.56, None),
        (-23.977, 0.69, (1.48749, 70.2)),  # 10
        (35.396, 0.51, None),
        (46.043, 3.04, (1.95906, 17.5)),
        (-41.114, d13, None),
        (-21.075, 0.59, (1.9165, 31.6)),
        (-221.424, d15, None),  # 15
        (0.0, 1.08, None),  # 16: stop
        (12.649, 3.29, (1.58573, 59.7)),
        (-858.606, 0.37, None),
        (16.8, 0.84, (1.95375, 32.3)),
        (11.63, 0.5, None),  # 20
        (14.196, 3.5, (1.43875, 94.9)),
        (-40.634, 0.51, None),
        (35.036, 0.6, (1.883, 40.8)),
        (9.382, 3.63, (1.51742, 52.4)),
        (-61.262, d25, None),  # 25
        (45.161, 1.15, (1.92286, 18.9)),
        (-68.589, 0.6, (1.95375, 32.3)),
        (15.847, d28, None),
        (101.148, 3.41, (1.53775, 74.7)),
        (-9.045, 0.6, (1.755, 52.3)),  # 30
        (30.237, 2.76, None),
        (32.332, 4.09, (1.54814, 45.8)),
        (-16.035, 3.79, None),
        (0.0, 2.0, (1.51633, 64.1)),
        (0.0, 7.15, None),  # 35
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
    # From surface 33, the last one with power, with the plates as thickness / index.
    out[f"bf_{position}"] = first_order(lens).bfl + (
        sum(t / (glass[0] if glass else 1) for _, t, glass in table[32:-1])
    )
print(json.dumps(out))
