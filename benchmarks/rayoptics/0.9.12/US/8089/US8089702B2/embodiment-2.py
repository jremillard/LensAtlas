"""US8089702B2/embodiment-2: zoom lens, 11 elements, 6.203 to 23.066 mm, f/3.65 to 4.66. RayOptics
0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent

POSITIONS = {  # focal length, F-number, d6, d13, d17, d20
    1: (6.203, 3.65, 0.4, 6.856, 7.74, 0.9),
    2: (10.662, 3.81, 3.788, 3.468, 4.905, 3.735),
    3: (23.066, 4.66, 6.856, 0.4, 0.695, 7.945),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    5: (-0.079, -1.14e-04, 5.552e-08, 1.744e-08, -1.434e-09),
    6: (0.007, 1.018e-05, 1.301e-06, -2.337e-08, -6.632e-10),
    7: (0.0, 7.799e-05, 3.076e-06, 1.623e-07, 3.792e-10),
    8: (0.0, -6.641e-04, 7.335e-06, -2.056e-06, 2.145e-07),
    14: (0.0, -1.46e-04, 1.482e-05, 4.687e-07, 3.397e-08),
    15: (0.0, 2.005e-04, 8.456e-06, 1.12e-06, 9.509e-09),
    18: (0.0, -1.001e-04, 4.09e-06, -8.39e-08, 6.934e-09),
}  # fmt: skip


def rows(d6, d13, d17, d20):
    """Surfaces 1 to 26: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (36.704, 0.75, (1.92286, 20.9)),  # 1: stop
        (11.511, 1.55, None),
        (0.0, 8.1, (1.90366, 42.984)),
        (0.0, 0.2, None),
        (10.71, 2.069, (1.6935, 53.2)),  # 5
        (-24.153, d6, None),
        (-62.064, 0.6, (1.85135, 40.1)),
        (5.432, 0.785, None),
        (-51.275, 0.43, (1.7859, 43.9)),
        (6.968, 1.442, (1.84666, 23.8)),  # 10
        (-18.701, 0.378, None),
        (-6.924, 0.43, (1.80611, 40.7)),
        (-26.916, d13, None),
        (12.892, 1.362, (1.58313, 59.5)),
        (-13.293, 0.2, None),  # 15
        (0.0, 1.5, None),
        (0.0, d17, None),
        (13.635, 2.813, (1.58313, 59.5)),
        (-5.606, 0.43, (1.8061, 33.3)),
        (-10.748, d20, None),  # 20
        (18.029, 0.43, (2.00069, 25.5)),
        (6.346, 1.703, None),
        (10.128, 2.007, (1.48749, 70.4)),
        (-47.032, 6.625, None),
        (0.0, 0.8, (1.5168, 64.2)),  # 25
        (0.0, 3.0, None),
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
