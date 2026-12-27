"""US9995916B2/table-5: zoom lens, 14 elements, 4.42 to 190 mm, f/1.6 to 6. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 15  # not given in the patent

POSITIONS = {  # focal length, F-number, d7, d14, d17, d19, d22, d24
    1: (4.42, 1.6, 0.6, 30.498, 0.934, 13.472, 5.893, 1.7),
    2: (42.0, 3.8, 22.697, 8.401, 2.217, 3.498, 13.453, 2.832),
    3: (190.0, 6.0, 28.945, 2.153, 5.661, 5.111, 1.2109, 10.0157),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    13: (-2.1767, 8.5974e-05, -2.5594e-07, -1.7355e-07, 3.3889e-09),
    14: (0.0, 2.2182e-04, -2.2324e-06, -4.3708e-08, 1.7303e-09),
    16: (-0.4791, -6.8827e-05, -2.841e-07, -5.4742e-10, 6.2026e-12),
    17: (-0.206, 7.5304e-05, -3.3024e-07, 1.8962e-09, -2.3815e-12),
    20: (-0.5983, -1.2093e-04, -6.8693e-07, 9.3917e-09, -2.4059e-11),
    23: (0.0, 4.9615e-05, -3.8633e-05, 1.3271e-06, -5.9009e-08),
    24: (2.3259, -2.7786e-04, -9.5528e-05, 3.0241e-06, -2.1381e-07),
    25: (-23.408, 9.4221e-04, -3.9285e-05, 1.2795e-06, -2.4067e-08),
    26: (-2.9102, 6.071e-04, 4.7424e-06, -1.5327e-06, 4.5962e-08),
}  # fmt: skip


def rows(d7, d14, d17, d19, d22, d24):
    """Surfaces 1 to 28: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (98.66, 1.0, (2.001, 29.13)),  # 1
        (37.704, 5.86, (1.497, 81.61)),
        (-284.72, 0.15, None),
        (38.638, 4.5, (1.497, 81.61)),
        (721.9, 0.15, None),  # 5
        (39.057, 3.277, (1.8042, 46.5)),
        (112.607, d7, None),
        (52.897, 0.6, (2.001, 29.13)),
        (9.084, 2.965, None),
        (-19.531, 0.5, (1.881, 40.14)),  # 10
        (15.49, 2.733, (1.95906, 17.47)),
        (-18.03, 0.381, None),
        (-11.624, 0.5, (1.85135, 40.1)),
        (101.931, d14, None),
        (0.0, 0.5, None),  # 15: stop
        (10.54, 5.348, (1.61881, 63.85)),
        (-20.994, d17, None),
        (65.947, 0.7, (1.91082, 35.25)),
        (10.871, d19, None),
        (11.461, 4.541, (1.4971, 81.56)),  # 20
        (-10.505, 0.7, (2.00069, 25.46)),
        (-13.299, d22, None),
        (174.955, 0.5, (1.8208, 42.71)),
        (8.086, d24, None),
        (24.859, 1.8, (1.53116, 56.04)),  # 25
        (-10.552, 1.6, None),
        (0.0, 0.8, (1.51633, 64.14)),
        (0.0, 3.3, None),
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
