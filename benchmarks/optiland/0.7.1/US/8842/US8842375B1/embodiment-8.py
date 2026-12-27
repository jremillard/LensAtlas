"""US8842375B1/embodiment-8: miniature camera lens, 5 elements, 3.86 mm, f/2.45. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 3.86 / 2.45

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.23, None),  # 1: stop
    (1.474, 0.405, (1.544, 55.9)),
    (3.156, 0.333, None),
    (2.883, 0.256, (1.65, 21.4)),
    (1.919, 0.221, None),  # 5
    (61.636, 0.516, (1.53, 55.8)),
    (-2.011, 0.302, None),
    (-0.82, 0.354, (1.65, 21.4)),
    (-1.196, 0.077, None),
    (1.537, 0.761, (1.535, 55.7)),  # 10
    (1.442, 0.6, None),
    (INF, 0.3, (1.517, 64.2)),
    (INF, 0.77, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-3.1039, 1.3169e-01, -3.5131e-03, 1.9582e-02, -2.2091e-02, 7.0521e-02, -4.7889e-02, 0.0),
    3: (-2.1903, -1.6798e-02, -1.7494e-02, 1.334e-01, -3.1055e-01, 3.2614e-01, -1.7796e-01, 0.0),
    4: (-27.605, -9.7025e-02, -1.5613e-01, -2.3955e-02, 2.1884e-01, -2.7967e-01, 6.4919e-02, 0.0),
    5: (2.2888, -2.3383e-01, 1.027e-01, -3.3504e-01, 5.3998e-01, -4.6491e-01, 1.4076e-01, 0.0),
    6: (-1.0, -3.2373e-02, -1.9311e-03, 1.2526e-01, -1.1771e-01, 4.1325e-02, -1.0924e-02, 0.0),
    7: (-5.3261, -1.0526e-01, -1.4719e-01, 4.2552e-01, -2.3189e-01, 3.2497e-02, 1.4157e-03, 0.0),
    8: (-3.4801, -1.8552e-02, -6.1998e-01, 1.5232e+00, -1.3455e+00, 5.4985e-01, -8.8694e-02, 0.0),
    9: (-7.1955, -3.5549e-01, 3.1711e-01, -1.4436e-01, 8.63e-02, -3.6066e-02, 5.3772e-03, 0.0),
    10: (-2.9183, -4.0908e-01, 2.7593e-01, -1.5049e-01, 5.3105e-02, -9.0896e-03, 4.9528e-04, 1.5477e-05),
    11: (-0.61296, -2.7427e-01, 1.1602e-01, -4.3203e-02, 1.0616e-02, -1.684e-03, 1.5558e-04, -7.0401e-06),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8, 5: 10}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US8842375B1/embodiment-8")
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
