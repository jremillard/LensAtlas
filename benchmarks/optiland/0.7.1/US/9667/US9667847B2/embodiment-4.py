"""US9667847B2/embodiment-4: miniature camera lens, 4 elements, 4.63 mm, f/2.45. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
OBJECT_DISTANCE = 500.0
STOP = 3
EPD = 4.63 / 2.45

ROWS = [  # radius, thickness, (index, Abbe number)
    (1.226, 0.792, (1.528, 55.7)),  # 1
    (-2.983, -0.094, None),
    (INF, 0.144, None),  # 3: stop
    (-5.773, 0.245, (1.621, 23.5)),
    (1.909, 1.534, None),  # 5
    (-1.935, 0.264, (1.621, 23.5)),
    (-1.371, 0.108, None),
    (-1.032, 0.28, (1.537, 55.9)),
    (-2.814, 0.3, None),
    (INF, 0.21, (1.51, 64.2)),  # 10
    (INF, 0.397, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    1: (-2.5966, 1.5492e-01, 2.4771e-03, -1.2269e-01, 1.9472e-01, -1.3417e-01, -6.9573e-03),
    2: (-9.5597, 5.4362e-03, 1.8445e-01, -7.9785e-01, 1.5064e+00, -1.4618e+00, 5.4389e-01),
    4: (-2.7666, -5.3978e-03, 2.3117e-01, -3.5751e-01, 2.3256e-01, 2.2943e-01, -2.5071e-01),
    5: (0.46687, 3.816e-02, -1.3371e-01, 2.5251e+00, -8.6018e+00, 1.4716e+01, -9.2552e+00),
    6: (-0.073951, -2.281e-01, -5.8678e-01, 1.6355e+00, -3.3696e+00, 2.1236e+00, 5.1696e-01),
    7: (-11.086, 2.8265e-02, 3.1954e-01, -3.2852e+00, 5.7597e+00, -5.0493e+00, 1.9943e+00),
    8: (0.049691, 1.3334e+00, -1.7078e+00, -5.0566e-01, 3.464e+00, -4.4868e+00, 2.1571e+00),
    9: (-1.1926, 2.9096e-01, -6.0678e-01, 3.4988e-01, -1.5106e-01, 3.4182e-02, -2.4459e-03),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 4, 3: 6, 4: 8}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, distance=INF, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US9667847B2/embodiment-4")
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


def paraxial_focus(lens):
    """Distance from the last surface of the table, for light parallel to the axis."""
    y, u = lens.paraxial.marginal_ray()
    return -value(y[-2]) / value(u[-2])


lens = build(ROWS, EPD, distance=OBJECT_DISTANCE)
out = {"f": value(lens.paraxial.f2())}
# From surface 9, the last one with power.
out["bf"] = paraxial_focus(build(ROWS, EPD)) + sum(thickness for _, thickness, _ in ROWS[8:-1])
for number, front in ELEMENTS.items():
    radius, thickness, _ = ROWS[front]  # the rear surface, with air behind it
    pair = [ROWS[front - 1], (radius, thickness, None)]
    out[f"f_element{number}"] = value(build(pair, 0.1, first=front, stop=1).paraxial.f2())
print(json.dumps(out))
