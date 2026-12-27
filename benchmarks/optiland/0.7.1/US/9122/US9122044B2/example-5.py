"""US9122044B2/example-5: zoom lens, 13 elements, 18.26 to 52.58 mm, f/3.67 to 5.51. Optiland
0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 10

POSITIONS = {  # focal length, F-number, d3, d9, d17, d22, d26
    1: (18.26, 3.67, 0.6, 14.64, 6.03, 3.22, 2.40376),
    2: (30.98, 4.5, 12.5, 8.19, 4.98, 13.66, 2.400417),
    3: (52.58, 5.51, 23.81, 3.43, 9.64, 22.07, 2.408562),
}

ASPHERES = {  # surface: K, A3, A4, ... A20
    6: (0.0, 1.1404379e-03, -4.0530378e-04, 1.2251518e-04, -1.4324617e-05, 5.6343956e-08, 5.3689092e-08, 2.8954438e-09, -7.8921347e-11, -1.9208812e-11, -1.63522e-12, -3.3472372e-14, -3.9561887e-15, -9.1694323e-16, -7.5834266e-17, -1.6160264e-17, 5.6159233e-18, 6.4581467e-19, -6.7408628e-20),
    7: (0.0, 6.4748482e-04, -1.4728231e-04, 4.1900305e-05, -2.1868481e-06, -7.3052346e-07, 9.184903e-09, 8.6426579e-09, 6.6013544e-10, -2.5517701e-11, -1.1351279e-11, -1.2245348e-12, -1.3047728e-14, 1.2104295e-14, 1.991428e-15, 1.0144906e-16, -1.7216237e-17, -3.0611317e-18, 2.2927421e-19),
    11: (0.0, 6.2992361e-05, 4.3212946e-05, 4.663001e-05, -7.6797404e-06, -1.7737598e-06, 9.2535946e-07, -1.0316257e-07, 2.4432437e-09, -9.8901243e-10, 1.3286896e-11, 3.1498485e-11, 3.7355152e-12, -3.3454255e-13, -7.666002e-14, -1.5173041e-14, 2.1571704e-16, 5.9777065e-16, -4.2111426e-17),
    12: (0.0, 6.5374491e-05, 2.7205562e-04, -4.5632282e-05, 2.8965538e-05, -5.7690368e-06, 2.7107102e-07, -7.5510848e-09, 1.9720358e-08, -3.2093721e-10, -4.9627441e-10, -7.1908018e-11, 7.3111257e-12, 6.0579228e-12, -8.0600542e-13, -1.765983e-14, -1.1260776e-15, 1.3705583e-15, -8.3201043e-17),
    16: (0.0, 7.4452347e-05, 1.8620705e-04, -2.1439399e-05, 6.7565058e-07, 5.2597928e-08, 6.8975355e-10, -8.4748976e-11, -1.8368209e-11, -3.1367409e-12, -5.8875751e-13, -1.0413319e-13, 3.1457723e-15, -2.9586408e-15, 1.6077504e-15, 8.7070923e-16, 1.2517194e-16, -7.9762503e-18, 8.8892136e-18),
    17: (0.0, 3.1336586e-04, 1.1862734e-04, -1.6561513e-05, 8.7189304e-07, -9.1035594e-09, -4.1110003e-10, 1.2280839e-12, -3.1821206e-13, -6.3746054e-13, -2.5249199e-13, -5.7380436e-14, -1.9364481e-14, -1.9828754e-15, -1.0507941e-15, 2.8333392e-16, 1.3508201e-16, 4.8953295e-18, -2.9590532e-19),
}  # fmt: skip


def rows(d3, d9, d17, d22, d26):
    """Surfaces 1 to 26: radius, thickness, (index, Abbe number)."""
    return [
        (55.7298, 1.36, (1.92286, 18.9)),  # 1
        (36.7596, 5.85, (1.83481, 42.73)),
        (355.71, d3, None),
        (456.2759, 1.0, (1.6271, 40.83)),
        (9.6536, 5.5, None),  # 5
        (-70.8788, 1.05, (1.69098, 52.95)),
        (29.855, 1.0, None),
        (20.614, 2.5, (1.92286, 18.9)),
        (67.7014, d9, None),
        (INF, 1.3, None),  # 10: stop
        (14.3213, 2.88, (1.80348, 40.44)),
        (54.4016, 1.57, None),
        (214748.3648, 0.71, (1.7161, 30.82)),
        (12.0887, 4.0, (1.497, 81.54)),
        (-12.1062, 2.81, None),  # 15
        (-27.6133, 1.0, (1.51999, 51.25)),
        (37.9995, d17, None),
        (66.5261, 1.8, (1.81999, 46)),
        (-139.2235, 2.5, None),
        (187.4324, 0.81, (1.90278, 35.4)),  # 20
        (17.9998, 3.85, (1.56723, 43.14)),
        (-1907.735, d22, None),
        (536.0187, 3.6, (1.76323, 47.46)),
        (-52.813, 11.83, None),
        (INF, 2.85, (1.5168, 64.2)),  # 25
        (INF, d26, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd):
    lens = Optic("US9122044B2/example-5")
    lens.surfaces.add(index=0, thickness=INF)
    for i, (radius, thickness, glass) in enumerate(table, start=1):
        extra = {}
        if i in ASPHERES:
            conic, *terms = ASPHERES[i]
            extra = {
                "surface_type": "odd_asphere",
                "conic": conic,
                "coefficients": [0.0, 0.0, *terms],  # starts with r^1
            }
        lens.surfaces.add(
            index=i,
            radius=radius,
            thickness=thickness,
            material=AbbeMaterial(*glass, model="buchdahl") if glass else "air",
            is_stop=i == STOP,
            **extra,
        )
    lens.surfaces.add(index=len(table) + 1)
    lens.set_aperture("EPD", epd)
    lens.fields.set_type("angle")
    lens.fields.add(y=0)
    lens.wavelengths.add(WAVELENGTH, is_primary=True)
    return lens


out = {}
for position, (focal, f_number, *spaces) in POSITIONS.items():
    table = rows(*spaces)
    lens = build(table, focal / f_number)
    out[f"f_{position}"] = value(lens.paraxial.f2())
print(json.dumps(out))
