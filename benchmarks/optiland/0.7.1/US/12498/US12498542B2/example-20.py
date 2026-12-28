"""US12498542B2/example-20: wide-angle lens, 13 elements, 14.35 mm, f/2.81. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 12
EPD = 14.35 / 2.81

ROWS = [  # radius, thickness, (index, Abbe number)
    (123.3553, 10.0002, (1.55032, 75.5)),  # 1
    (23.2287, 7.411, None),
    (40.7226, 3.0626, (1.497, 81.61)),
    (13.5631, 12.2197, None),
    (-31.6657, 1.4047, (1.497, 81.61)),  # 5
    (16.2191, 6.735, (1.5168, 64.2)),
    (-19.9465, 0.4056, None),
    (-16.7628, 1.2582, (1.4971, 81.56)),
    (-109.3056, 2.0033, None),
    (-172.3988, 3.2466, (1.52841, 76.45)),  # 10
    (-16.9852, 0.1162, None),
    (INF, 2.9189, None),  # 12: stop
    (-30.3087, 3.0814, (1.497, 81.61)),
    (-14.7905, 0.9121, None),
    (56.7531, 5.6194, (1.4971, 81.56)),  # 15
    (-19.9679, 0.1001, None),
    (-33.2777, 1.2157, (1.58144, 40.89)),
    (102.8252, 4.6423, (1.497, 81.61)),
    (-16.7519, 1.4181, (1.56732, 42.84)),
    (-74.9691, 0.5265, None),  # 20
    (-2296.8563, 1.0, (1.8061, 40.73)),
    (34.2026, 1.2535, None),
    (42.9421, 7.2892, (1.497, 81.61)),
    (-148.506, 19.5048, None),
]

ASPHERES = {  # surface: K, A3, A4, ... A20
    8: (0.0, -4.4408921e-17, 1.416746e-04, -9.8181091e-05, 3.7353955e-05, -7.8381722e-06, 1.0010487e-06, -7.2125748e-08, -6.2692338e-10, 8.1028819e-10, -7.4188695e-11, -6.1294722e-14, 4.2682887e-13, -2.0197269e-14, -6.9528391e-16, 7.3862443e-17, -5.7513055e-19, -8.2147282e-20, 1.9034091e-21),
    9: (0.0, -7.1557343e-19, 1.3896225e-04, 1.8460676e-06, 9.626252e-07, 1.2860857e-07, -4.5148047e-08, -3.0619264e-10, 5.6702735e-10, -1.7549767e-12, -3.7344961e-12, 1.571392e-14, 1.4366583e-14, -5.0477891e-17, -3.243761e-17, 7.7099272e-20, 3.9877308e-20, -4.6654824e-23, -2.0622097e-23),
    15: (0.0, 6.9388939e-19, -4.4263309e-05, -3.8935103e-06, 8.9347507e-07, 3.1516543e-08, -2.4731951e-08, 3.3874977e-11, 4.0491572e-10, -8.4895943e-12, -3.3324326e-12, 7.9604776e-14, 1.5045581e-14, -3.3820047e-16, -3.7960252e-17, 7.1229766e-19, 4.9778284e-20, -6.042896e-22, -2.5890578e-23),
    16: (0.0, -3.469447e-19, -7.4868457e-05, -7.7071747e-06, 1.0511055e-06, 2.6066228e-07, -3.1092319e-08, -3.8484757e-09, 5.4413327e-10, 2.9774721e-11, -5.0330165e-12, -1.4728843e-13, 2.6914178e-14, 4.6026957e-16, -8.4999311e-17, -8.1882305e-19, 1.4839846e-19, 6.2784202e-22, -1.1082038e-22),
    21: (0.0, -9.1479558e-20, -7.9215388e-05, 4.5910947e-06, 1.7564737e-06, -5.1952284e-08, -1.4717002e-08, 2.9676974e-10, 3.4032362e-11, -1.1292912e-12, 2.721851e-13, 2.8513201e-15, -2.2759815e-15, -4.7103466e-18, 7.1383885e-18, 4.7981754e-21, -1.0665447e-20, -2.3663963e-24, 6.2991796e-24),
    22: (0.0, -1.0842022e-20, -1.4068064e-05, 1.4404869e-06, 1.3572614e-06, 1.4431773e-08, -1.7813421e-08, -3.2660067e-10, 1.0771744e-10, 2.2625675e-12, -3.3130003e-13, -8.2445499e-15, 4.1688457e-16, 1.6829049e-17, 2.7490922e-19, -1.8022891e-20, -1.3021965e-21, 7.7710977e-24, 9.9619043e-25),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US12498542B2/example-20")
lens.surfaces.add(index=0, thickness=INF)
for i, (radius, thickness, glass) in enumerate(ROWS, start=1):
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
lens.surfaces.add(index=len(ROWS) + 1)
lens.set_aperture("EPD", EPD)
lens.fields.set_type("angle")
lens.fields.add(y=0)
lens.wavelengths.add(WAVELENGTH, is_primary=True)


def paraxial_focus(lens):
    """Distance from the last surface of the table, for light parallel to the axis."""
    y, u = lens.paraxial.marginal_ray()
    return -value(y[-2]) / value(u[-2])


out = {"f": value(lens.paraxial.f2())}
out["bf"] = paraxial_focus(lens)
print(json.dumps(out))
