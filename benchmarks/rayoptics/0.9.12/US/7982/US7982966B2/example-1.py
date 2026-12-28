"""US7982966B2/example-1: zoom lens, 12 elements, 4.76 to 13.6 mm, f/3.39 to 5.1. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 16

POSITIONS = {  # focal length, F-number, d8, d13, d19, d24, d28
    1: (4.76, 3.39, 1.2108, 6.4865, 5.9585, 5.1473, 0.606631),
    2: (10.895, 4.5, 5.8514, 1.846, 2.3201, 8.7857, 0.609605),
    3: (13.6, 5.1, 6.6474, 1.05, 1.1, 10.0058, 0.61163),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    7: (-5.2112, 6.3347e-05, -1.3742e-06, 2.0994e-08, -2.1938e-10),
    10: (-10.0, 1.8903e-03, -7.0975e-05, 2.634e-06, 3.383e-08),
    14: (-0.7028, 1.1297e-04, 1.9446e-05, 6.7916e-07, -1.0642e-08),
    21: (1.5363, 6.8503e-04, -7.8123e-07, 1.0665e-06, -4.1646e-08),
}  # fmt: skip


def rows(d8, d13, d19, d24, d28):
    """Surfaces 1 to 28: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (18.5837, 0.8, (1.94594, 17.98)),  # 1
        (9.2523, 1.95, None),
        (21.1675, 0.8, (1.94594, 17.98)),
        (12.1051, 1.95, None),
        (0.0, 10.0, (1.883, 40.76)),  # 5
        (0.0, 0.3, None),
        (16.6856, 2.59, (1.77377, 47.17)),
        (-17.486, d8, None),
        (120.1506, 0.8, (1.85135, 40.1)),
        (8.6224, 1.45, None),  # 10
        (-11.4881, 0.8, (1.816, 46.62)),
        (8.5611, 1.31, (1.94594, 17.98)),
        (-462.6937, d13, None),
        (6.254, 1.52, (1.58913, 61.25)),
        (-23.4186, 0.5, None),  # 15
        (0.0, 0.5, None),  # 16: stop
        (16.9167, 1.87, (1.6516, 58.55)),
        (-3.8752, 0.8, (1.83481, 42.71)),
        (9.4841, d19, None),
        (11.5818, 2.15, (1.60602, 57.44)),  # 20
        (-10.2025, 0.2, None),
        (5.6247, 2.05, (1.497, 81.54)),
        (36.4651, 0.8, (1.92286, 20.88)),
        (5.3918, d24, None),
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
