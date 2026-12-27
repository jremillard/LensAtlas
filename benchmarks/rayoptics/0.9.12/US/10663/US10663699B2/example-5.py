"""US10663699B2/example-5: zoom lens, 24 elements, 8.16 to 188.656 mm, f/1.87 to 2.97. RayOptics
0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import RadialPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 28

POSITIONS = {  # focal length, F-number, d12, d14, d24, d27
    1: (8.16, 1.87, 0.657, 0.563, 50.686, 19.224),
    2: (102.733, 2.28, 49.318, 8.385, 1.217, 12.211),
    3: (188.656, 2.97, 55.085, 7.019, 8.034, 0.993),
}

ASPHERES = {  # surface: K, A4, A5, ... A20
    13: (0.2000001, -9.5552384e-07, -2.6845852e-07, 1.6642204e-08, 3.7856429e-11, -7.915998e-12, -1.7454568e-12, 4.7873881e-14, -1.763944e-15, -4.4312877e-16, 2.0795716e-17, 6.1248859e-18, -4.6767275e-19, 6.7211673e-21, 7.2057144e-22, -3.4885178e-23, 7.3551234e-25, -5.1964691e-26),
    15: (-0.20000144, 4.8192625e-06, 2.1463167e-07, -1.5235795e-08, -1.3987315e-09, 2.1543265e-11, 7.9462631e-12, 3.3945583e-13, -5.2095092e-14, -3.1263755e-16, -1.3296622e-16, 3.3418802e-18, 6.9986277e-19, -1.2546087e-20, 6.027424e-21, -4.7569503e-22, 2.9036571e-23, -1.5380353e-24),
    30: (0.1970675, 1.2960155e-06, -2.8442538e-08, 3.2446054e-09, -2.5375144e-11, -4.8818495e-12, -8.210021e-14, -7.8036255e-16, 2.2903133e-16, 1.9634109e-17, 9.9975057e-19, 8.9339074e-20, 1.55651e-21, 1.2160918e-22, -6.0140872e-23, 1.2779251e-25, -3.315046e-26, 5.4623992e-27),
}  # fmt: skip


def rows(d12, d14, d24, d27):
    """Surfaces 1 to 48: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (-137.52951, 2.375, (1.8061, 33.27)),  # 1
        (251.29815, 2.5, None),
        (413.8869, 10.0, (1.43387, 95.18)),
        (-157.18891, 1.537, None),
        (399.48117, 9.897, (1.43387, 95.18)),  # 5
        (-157.33456, 8.922, None),
        (173.19494, 6.5, (1.43387, 95.18)),
        (-1747.86479, 0.12, None),
        (148.54602, 7.75, (1.497, 81.54)),
        (-595.85862, 0.705, None),  # 10
        (67.66036, 4.752, (1.76385, 48.49)),
        (115.09586, d12, None),
        (85.88907, 2.314, (1.65412, 39.68)),
        (0.0, d14, None),
        (-843.64448, 0.85, (2.001, 29.13)),  # 15
        (15.95503, 5.026, None),
        (-55.74656, 0.8, (2.001, 29.13)),
        (69.93146, 1.385, None),
        (-194.3392, 7.096, (1.89286, 20.36)),
        (-13.99973, 0.874, (1.8919, 37.13)),  # 20
        (233.98754, 0.223, None),
        (43.2332, 4.78, (1.618, 63.33)),
        (-34.73415, 0.971, (1.90366, 31.31)),
        (-34.93381, d24, None),
        (-28.56493, 0.81, (1.883, 40.76)),  # 25
        (70.89085, 2.0, (1.95906, 17.47)),
        (-163.00384, d27, None),
        (0.0, 1.516, None),  # 28: stop
        (173.12899, 3.927, (1.76385, 48.49)),
        (-52.67462, 0.123, None),  # 30
        (95.45161, 6.261, (1.51633, 64.14)),
        (-40.16818, 1.2, (1.8485, 43.79)),
        (-338.97528, 34.26, None),
        (88.60524, 5.058, (1.58267, 46.42)),
        (-54.7303, 0.614, None),  # 35
        (42.17298, 5.171, (1.48749, 70.24)),
        (-76.49827, 1.21, (1.91082, 35.25)),
        (35.76959, 1.589, None),
        (56.44433, 6.692, (1.51633, 64.14)),
        (-22.30483, 1.2, (1.8919, 37.13)),  # 40
        (-83.22073, 1.205, None),
        (105.38657, 4.58, (1.51633, 64.14)),
        (-38.15009, 0.2, None),
        (0.0, 1.0, (1.51633, 64.14)),
        (0.0, 5.778, None),  # 45
        (0.0, 33.0, (1.60859, 46.44)),
        (0.0, 13.2, (1.51633, 64.05)),
        (0.0, 4.59, None),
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
