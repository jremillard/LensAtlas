"""US11237360B2/embodiment-2: wide-angle lens, 6 elements, 2.61 mm, f/2.2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 5
EPD = 2.61 / 2.2

ROWS = [  # radius, thickness, (index, Abbe number)
    (7.45, 0.2, (1.559, 40.4)),  # 1
    (1.537, 0.538, None),
    (2.164, 0.684, (1.53, 55.8)),
    (-4.096, -0.062, None),
    (INF, 0.474, None),  # 5: stop
    (2.47, 0.2, (1.669, 19.5)),
    (2.495, 0.127, None),
    (-8.996, 0.679, (1.515, 56.5)),
    (3.343, 0.052, None),
    (1.69, 1.169, (1.544, 56)),  # 10
    (-1.49, 0.117, None),
    (5.1, 0.695, (1.688, 18.7)),
    (1.172, 0.6, None),
    (INF, 0.21, (1.517, 64.2)),
    (INF, 0.407, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    1: (-24.75, 1.5408e-01, -1.9841e-01, 1.3091e-01, -5.5575e-02, 1.3148e-02, -1.3478e-03, 0.0, 0.0, 0.0),
    2: (-11.788, 6.1419e-01, -7.4719e-01, 8.8941e-01, -7.3811e-01, 3.9618e-01, -8.5225e-02, 0.0, 0.0, 0.0),
    3: (3.6063, -8.4279e-03, 1.2197e-02, -1.1869e-01, 2.8716e-01, -3.2989e-01, 1.626e-01, 0.0, 0.0, 0.0),
    4: (22.411, -2.0866e-02, 1.1742e-01, -2.7411e-01, 1.1399e+00, -1.8972e+00, 1.4651e+00, -1.2327e-03, 0.0, 0.0),
    6: (-34.083, 1.1695e-01, -8.5949e-01, 1.682e+00, -2.2876e+00, 1.6319e+00, -4.4904e-01, 0.0, 0.0, 0.0),
    7: (-0.078058, -5.3808e-02, -3.5563e-01, 6.1788e-01, -6.7695e-01, 4.0804e-01, -9.5128e-02, 0.0, 0.0, 0.0),
    8: (15.442, 4.6995e-02, -4.5714e-02, -7.9018e-03, 6.7329e-02, -4.5562e-02, 1.2005e-02, 0.0, 0.0, 0.0),
    9: (-42.557, -2.0055e-01, -8.0056e-02, 1.1904e-01, -1.1828e-01, 8.3507e-02, -2.6254e-02, 2.782e-03, -3.4693e-04, 1.2826e-04),
    10: (-6.6841, -3.955e-02, -1.7403e-02, -3.8054e-02, 4.2761e-02, -3.7345e-02, 2.041e-02, -3.8896e-03, 0.0, 0.0),
    11: (-0.40915, 3.4136e-01, -4.3001e-01, 5.957e-01, -6.4453e-01, 4.5249e-01, -2.0147e-01, 5.51e-02, -8.398e-03, 5.4309e-04),
    12: (-0.51227, -1.8986e-02, -2.8473e-01, 3.0498e-01, -1.8179e-01, 6.5258e-02, -1.3893e-02, 1.6858e-03, -1.0668e-04, 2.714e-06),
    13: (-1.0082, -2.9489e-01, 1.473e-01, -5.8146e-02, 1.7003e-02, -3.5746e-03, 5.2167e-04, -4.9989e-05, 2.8226e-06, -7.1051e-08),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 3, 3: 6, 4: 8, 5: 10, 6: 12}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US11237360B2/embodiment-2")
    lens.surfaces.add(index=0, thickness=INF)
    for i, (radius, thickness, glass) in enumerate(table, start=1):
        extra = {}
        number = first + i - 1  # in the lens
        if number in ASPHERES:
            conic, *terms = ASPHERES[number]
            extra = {
                "surface_type": "even_asphere",
                "conic": conic,
                "coefficients": [0.0, *terms],  # starts with r^2
            }
        lens.surfaces.add(
            index=i,
            radius=radius,
            thickness=thickness,
            material=AbbeMaterial(*glass, model="buchdahl") if glass else "air",
            is_stop=i == stop,
            **extra,
        )
    lens.surfaces.add(index=len(table) + 1)
    lens.set_aperture("EPD", epd)
    lens.fields.set_type("angle")
    lens.fields.add(y=0)
    lens.wavelengths.add(WAVELENGTH, is_primary=True)
    return lens


lens = build(ROWS, EPD)
out = {"f": value(lens.paraxial.f2())}
for number, front in ELEMENTS.items():
    radius, thickness, _ = ROWS[front]  # the rear surface, with air behind it
    pair = [ROWS[front - 1], (radius, thickness, None)]
    out[f"f_element{number}"] = value(build(pair, 0.1, first=front, stop=1).paraxial.f2())
print(json.dumps(out))
