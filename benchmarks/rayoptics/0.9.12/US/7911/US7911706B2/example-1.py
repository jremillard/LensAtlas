"""US7911706B2/example-1: zoom lens, 12 elements, 4.76 to 16 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 16

POSITIONS = {  # focal length, F-number, d8, d13, d19, d24, d28; F/4 is assumed, no result depends on it
    1: (4.76, 4.0, 1.2186, 7.5858, 6.7709, 5.6475, 0.602568),
    2: (10.895, 4.0, 6.2361, 2.5683, 3.1651, 9.2532, 0.603001),
    3: (16.0, 4.0, 7.7544, 1.05, 1.1, 11.3183, 0.603502),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    7: (-5.3192, 5.7533e-05, -9.7251e-07, 5.6654e-09, -3.8484e-12),
    10: (-10.0, 1.3708e-03, -5.028e-05, 1.6668e-06, 7.8186e-09),
    14: (-0.578, 1.7499e-04, 1.7178e-05, 9.9604e-07, -1.153e-11),
    21: (-0.12, 4.5013e-04, -8.6183e-07, 5.788e-07, -2.6469e-08),
}  # fmt: skip


def rows(d8, d13, d19, d24, d28):
    """Surfaces 1 to 28: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (18.6052, 0.8, (1.94594, 17.98)),  # 1
        (9.2332, 1.95, None),
        (20.5794, 0.8, (1.94594, 17.98)),
        (12.2688, 1.95, None),
        (0.0, 10.0, (1.883, 40.76)),  # 5
        (0.0, 0.3, None),
        (17.1158, 2.6, (1.77377, 47.17)),
        (-17.3727, d8, None),
        (-32.1726, 0.8, (1.85135, 40.1)),
        (9.3884, 1.03, None),  # 10
        (-28.0662, 0.8, (1.816, 46.62)),
        (7.5136, 1.37, (1.94594, 17.98)),
        (71.7778, d13, None),
        (6.2231, 1.47, (1.58913, 61.25)),
        (-30.2015, 0.5, None),  # 15
        (0.0, 0.5, None),  # 16: stop
        (17.7088, 1.85, (1.6516, 58.55)),
        (-3.7876, 0.8, (1.8348, 42.71)),
        (10.2556, d19, None),
        (11.4173, 2.15, (1.60602, 57.44)),  # 20
        (-11.3941, 0.2, None),
        (5.7634, 2.05, (1.497, 81.54)),
        (21.674, 0.8, (1.92286, 20.88)),
        (5.2619, d24, None),
        (0.0, 0.55, (1.54437, 70.51)),  # 25
        (0.0, 0.4, None),
        (0.0, 0.5, (1.51633, 64.14)),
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
