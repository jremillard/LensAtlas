"""US12498542B2/example-16: wide-angle lens, 13 elements, 14.19 mm, f/2.81. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 12
EPD = 14.19 / 2.81

ROWS = [  # radius, thickness, (index, Abbe number)
    (90.9993, 10.0, (1.83481, 42.72)),  # 1
    (23.5045, 9.3068, None),
    (25.2675, 1.0, (1.497, 81.61)),
    (12.5852, 11.3705, None),
    (-29.9738, 1.1211, (1.497, 81.61)),  # 5
    (23.3671, 7.3251, (1.6134, 44.27)),
    (-23.5126, 0.6988, None),
    (-18.8883, 1.4154, (1.4971, 81.56)),
    (-1632.853, 1.3327, None),
    (-961.19, 5.8996, (1.55032, 75.5)),  # 10
    (-21.2596, 1.5319, None),
    (INF, 0.7109, None),  # 12: stop
    (-44.8641, 2.6485, (1.497, 81.61)),
    (-16.9379, 0.3178, None),
    (38.7705, 5.297, (1.55332, 71.68)),  # 15
    (-22.9951, 0.0998, None),
    (-49.7712, 1.0898, (1.69895, 30.05)),
    (82.3296, 0.2082, None),
    (56.1459, 4.8469, (1.497, 81.61)),
    (-20.5506, 1.0001, (1.64769, 33.84)),  # 20
    (-120.7579, 0.1055, None),
    (752.7617, 1.0015, (1.8061, 40.73)),
    (30.2976, 8.3457, None),
    (46.3084, 8.0377, (1.497, 81.61)),
    (-603.8195, 12.6651, None),  # 25
]

ASPHERES = {  # surface: K, A3, A4, ... A20
    8: (0.0, -1.3322676e-16, 1.7144053e-04, -9.8905146e-05, 3.603018e-05, -7.8194176e-06, 1.0269039e-06, -7.2446962e-08, -8.9938894e-10, 8.1199596e-10, -7.2541049e-11, -6.6092568e-14, 4.208652e-13, -2.018935e-14, -6.8247005e-16, 7.3854775e-17, -5.9023423e-19, -8.2143724e-20, 1.9109424e-21),
    9: (0.0, 7.995991e-20, 1.4937138e-04, -1.7447544e-07, -5.8394544e-07, 1.9088421e-07, -1.6303516e-08, -1.3949566e-09, 2.8071906e-10, 5.8384675e-12, -2.0491891e-12, -1.4712123e-14, 8.3021524e-15, 2.111917e-17, -1.9345365e-17, -1.477698e-20, 2.4298251e-20, 2.9487869e-24, -1.2766369e-23),
    15: (0.0, 8.6736174e-19, -1.853922e-05, -5.6229592e-06, 9.4050699e-07, 5.6854054e-08, -2.6788578e-08, -1.7201934e-10, 4.197911e-10, -7.4645021e-12, -3.3897391e-12, 7.6585334e-14, 1.519015e-14, -3.3322049e-16, -3.8238864e-17, 7.0825301e-19, 5.016531e-20, -6.0319791e-22, -2.6150539e-23),
    16: (0.0, 5.2041704e-19, -4.0279123e-05, -6.349666e-06, 3.7884733e-07, 2.545918e-07, -2.2663244e-08, -3.8662291e-09, 4.696087e-10, 3.0118809e-11, -4.5832569e-12, -1.4932005e-13, 2.5163159e-14, 4.6632996e-16, -8.0855981e-17, -8.2800931e-19, 1.4301038e-19, 6.3347762e-22, -1.078744e-22),
    22: (0.0, 0.0, -7.1334347e-05, 9.3123555e-07, 1.6002695e-06, 1.7847956e-09, -1.72891e-08, -1.1164513e-10, 9.0633312e-11, 8.8878277e-13, -1.70724e-13, -3.6775802e-15, -4.2949162e-16, 8.6207862e-18, 2.7786832e-18, -1.0791923e-20, -5.1558772e-21, 5.5924922e-24, 3.3976679e-24),
    23: (0.0, 2.1684043e-20, -9.9329091e-06, -1.9326437e-06, 1.1999578e-06, 6.413863e-08, -1.7995176e-08, -7.5640785e-10, 1.2932337e-10, 4.7712598e-12, -5.2647983e-13, -1.7771406e-14, 1.2512494e-15, 3.9080079e-17, -1.6561487e-18, -4.6899542e-20, 1.0312072e-21, 2.3676402e-23, -1.5949256e-25),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US12498542B2/example-16")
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
