"""US10466442B2/embodiment-8: miniature camera lens, 4 elements, 3.16 mm, f/2.17. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
OBJECT_DISTANCE = 500.0
STOP = 1
EPD = 3.16 / 2.17

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, 0.015, None),  # 1: stop
    (INF, 0.237, (1.451, 67.8)),
    (INF, 0.015, None),
    (INF, 0.299, (1.508, 64.2)),
    (INF, 0.08, None),  # 5
    (1.1, 0.678, (1.594, 26)),
    (-1.485, 0.099, None),
    (-0.567, 0.289, (1.634, 20.4)),
    (-9.008, 0.098, None),
    (0.488, 0.25, (1.626, 21.5)),  # 10
    (0.477, 1.237, None),
    (-11.866, 0.5, (1.617, 23.5)),
    (-1.434, 0.122, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    6: (-1.2584, 8.9348e-02, -2.0224e-01, 4.0191e-01, -8.9318e-01, 5.5802e-01),
    7: (-7.8209, 3.7559e-01, -2.1187e+00, 6.9509e+00, -8.645e+00, 3.6031e+00),
    8: (-6.5102, 6.6367e-01, -2.0129e+00, 7.2273e+00, -9.0508e+00, 4.1968e+00),
    9: (65.785, 1.3676e+00, -6.4244e+00, 2.8473e+01, -6.5896e+01, 6.6661e+01),
    10: (-1.9532, 5.2032e-03, -1.9039e+00, -3.9046e-01, 4.1296e+00, -4.3081e+00),
    11: (-0.9842, 3.465e-01, -6.889e+00, 1.7603e+01, -1.9328e+01, 4.2202e+00),
    12: (-99.0, -9.2676e-02, 8.0382e-01, -2.562e+00, 4.4182e+00, -2.8376e+00),
    13: (1.1995, -1.7465e-01, 1.4557e+00, -4.0995e+00, 6.0368e+00, -3.2081e+00),
}  # fmt: skip

ELEMENTS = {1: 6, 2: 8, 3: 10, 4: 12}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, distance=INF, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US10466442B2/embodiment-8")
    lens.surfaces.add(index=0, thickness=distance)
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


lens = build(ROWS, EPD, distance=OBJECT_DISTANCE)
out = {"f": value(lens.paraxial.f2())}
for number, front in ELEMENTS.items():
    radius, thickness, _ = ROWS[front]  # the rear surface, with air behind it
    pair = [ROWS[front - 1], (radius, thickness, None)]
    out[f"f_element{number}"] = value(build(pair, 0.1, first=front, stop=1).paraxial.f2())
print(json.dumps(out))
