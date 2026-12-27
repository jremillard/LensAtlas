"""US11579412B2/embodiment-5: miniature camera lens, 8 elements, 6.61 mm, f/1.4. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 6.61 / 1.4

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -1.166, None),  # 1: stop
    (2.795, 1.283, (1.545, 56.1)),
    (17.356, 0.133, None),
    (-34.065, 0.32, (1.669, 19.4)),
    (9.039, 0.37, None),  # 5
    (3.869, 0.33, (1.669, 19.4)),
    (4.062, 0.191, None),
    (INF, -0.054, None),
    (19.811, 0.395, (1.544, 56)),
    (-49.026, 0.041, None),  # 10
    (39.319, 0.373, (1.544, 56)),
    (32.42, 0.536, None),
    (9.032, 0.438, (1.566, 37.4)),
    (5.413, -0.433, None),
    (INF, 0.69, None),  # 15
    (2.584, 0.499, (1.544, 56)),
    (6.613, 1.076, None),
    (-15.433, 0.541, (1.534, 55.9)),
    (3.469, 0.5, None),
    (INF, 0.21, (1.517, 64.2)),  # 20
    (INF, 0.306, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    2: (-0.16341, 3.2122e-04, -1.2559e-04, 6.8685e-04, -5.6141e-04, 1.8424e-04, -2.6711e-05, 1.3584e-06, 0.0, 0.0),
    3: (-19.233, -1.8049e-02, 2.5859e-02, -2.5037e-02, 1.1715e-02, -2.5437e-03, 2.5339e-04, -9.3366e-06, 0.0, 0.0),
    4: (-66.861, -3.0656e-02, 6.1611e-02, -6.184e-02, 3.4257e-02, -1.0464e-02, 1.7951e-03, -1.5976e-04, 5.1864e-06, 6.1601e-08),
    5: (11.285, -3.5046e-02, 6.2573e-02, -6.3359e-02, 3.9718e-02, -1.5313e-02, 3.6568e-03, -5.22e-04, 3.9641e-05, -1.1793e-06),
    6: (-0.18972, -3.507e-02, -3.0714e-02, 5.701e-02, -5.1008e-02, 2.6183e-02, -7.8852e-03, 1.3609e-03, -1.2351e-04, 4.536e-06),
    7: (-4.791, -2.6152e-02, 1.2464e-02, -2.0897e-02, 1.4296e-02, -5.3187e-03, 1.3717e-03, -2.5769e-04, 2.9877e-05, -1.4986e-06),
    9: (33.071, -7.182e-02, 1.8996e-01, -2.3125e-01, 1.5892e-01, -6.7096e-02, 1.7705e-02, -2.8253e-03, 2.4721e-04, -9.0389e-06),
    10: (-42.971, -1.3183e-01, 2.8025e-01, -2.8143e-01, 1.7497e-01, -7.0333e-02, 1.8101e-02, -2.8843e-03, 2.6115e-04, -1.0339e-05),
    11: (-2.2639, -4.5373e-02, 8.0514e-02, -7.3704e-02, 4.2032e-02, -1.4683e-02, 2.9414e-03, -2.9705e-04, 9.4492e-06, 2.9435e-07),
    12: (-19.875, 2.8089e-02, -6.3269e-02, 5.2931e-02, -2.8045e-02, 9.9748e-03, -2.3568e-03, 3.5341e-04, -3.0152e-05, 1.1004e-06),
    13: (0.2348, -5.1145e-02, 5.8347e-02, -4.969e-02, 2.6085e-02, -8.8299e-03, 1.881e-03, -2.4303e-04, 1.7337e-05, -5.1848e-07),
    14: (-4.8317, -1.096e-01, 8.6681e-02, -5.385e-02, 2.3058e-02, -6.5656e-03, 1.1896e-03, -1.2996e-04, 7.7537e-06, -1.9338e-07),
    16: (-0.75549, -3.7576e-02, 3.4691e-03, -4.0132e-03, 2.0578e-03, -5.5893e-04, 8.456e-05, -7.0788e-06, 3.0695e-07, -5.3916e-09),
    17: (-36.826, 5.4137e-02, -4.1244e-02, 1.4315e-02, -3.2005e-03, 4.6738e-04, -4.3892e-05, 2.5461e-06, -8.2707e-08, 1.146e-09),
    18: (0.70844, -6.9063e-02, 1.2782e-02, -7.3645e-04, -7.8002e-05, 1.8992e-05, -1.7053e-06, 8.2233e-08, -2.0908e-09, 2.1923e-11),
    19: (-1.1066, -7.3722e-02, 1.702e-02, -2.6941e-03, 2.8185e-04, -1.8736e-05, 7.132e-07, -1.1464e-08, -6.8554e-11, 3.208e-12),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 9, 5: 11, 6: 13, 7: 16, 8: 18}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US11579412B2/embodiment-5")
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
