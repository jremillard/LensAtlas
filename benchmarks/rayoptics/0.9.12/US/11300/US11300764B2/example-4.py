"""US11300764B2/example-4: zoom lens, 16 elements, 16.529 to 77.9 mm, f/4.12. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import RadialPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 14

POSITIONS = {  # focal length, F-number, d5, d13, d21, d24
    1: (16.529, 4.12, 0.8, 22.958, 2.498, 3.826),
    2: (36.603, 4.12, 12.423, 6.937, 3.95, 18.352),
    3: (77.9, 4.12, 37.532, 1.196, 3.02, 28.365),
}

ASPHERES = {  # surface: K, A4, A5, ... A10
    6: (0.0, -2.1573661e-05, 3.492103e-06, 8.2025268e-08, -1.5931433e-08, -3.150658e-11, 3.3946573e-11, -6.0576814e-13),
    7: (0.0, -3.902274e-05, 1.1943667e-06, 4.2655315e-07, -3.3045461e-08, 4.3607644e-10, 1.1452099e-10, -3.0153512e-12),
    15: (0.0, -4.8405706e-05, 8.8946671e-06, -2.1312271e-06, 9.2082608e-08, 1.3166819e-08, -1.3579324e-09, -4.2184579e-11),
    16: (0.0, -4.4169435e-05, 1.5305559e-05, -3.5539537e-06, 2.3009141e-07, 1.4786052e-08, -3.5116072e-09, 1.2094256e-10),
    20: (0.0, -5.2874727e-05, -7.3734243e-06, 8.6426532e-06, -2.6160163e-06, 3.9003698e-07, -3.0978989e-08, 1.0991537e-09),
    21: (0.0, 2.3466953e-05, -8.3472818e-06, 7.176317e-06, -1.959669e-06, 2.7207633e-07, -2.0482438e-08, 7.1873611e-10),
    28: (0.0, -4.1957056e-06, 4.6862198e-06, -4.8423437e-07, 1.4614956e-08, 2.082755e-09, -1.8838102e-10, 5.3234032e-12),
    29: (0.0, 2.596374e-05, -1.8441578e-06, 1.9590948e-07, 2.5074796e-09, -1.3312155e-09, 8.4706074e-11, -9.1069571e-13),
}  # fmt: skip


def rows(d5, d13, d21, d24):
    """Surfaces 1 to 31: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (140.1592, 1.5, (1.92286, 18.9)),  # 1
        (76.57562, 4.6, (1.7725, 49.6)),
        (338.17154, 0.15, None),
        (61.25862, 4.716, (1.77423, 47.35)),
        (190.24297, d5, None),  # 5
        (416.65153, 1.5, (1.80998, 40.95)),
        (14.5481, 8.214, None),
        (-19.31908, 0.7, (1.67439, 37.17)),
        (-115.85599, 0.15, None),
        (98.21866, 4.473, (1.94595, 17.98)),  # 10
        (-36.04825, 1.33, None),
        (-21.4767, 0.7, (1.83667, 23.17)),
        (-30.1967, d13, None),
        (0.0, 0.5, None),  # 14: stop
        (16.81445, 5.001, (1.68948, 31.02)),  # 15
        (-245.46598, 0.174, None),
        (34.32449, 0.7, (1.85896, 22.73)),
        (11.10736, 3.01, (1.618, 63.33)),
        (16.22876, 1.6, None),
        (17.65941, 5.267, (1.497, 81.61)),  # 20
        (-22.39316, d21, None),
        (130.9302, 2.0, (1.84666, 23.78)),
        (-90.34011, 0.61, (1.8044, 39.59)),
        (18.8635, d24, None),
        (120.70098, 3.0, (1.77357, 50.62)),  # 25
        (-99.45133, 1.31, (1.76574, 43.54)),
        (123.89655, 0.974, None),
        (-101.34788, 3.778, (1.58313, 59.38)),
        (-27.8702, 14.622, None),
        (0.0, 2.85, (1.5168, 64.2)),  # 30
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
            sm.ifcs[sm.cur_surface].profile = RadialPolynomial(
                r=radius,
                cc=conic,
                coefs=[0.0, 0.0, 0.0, *terms],  # starts with r^1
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
