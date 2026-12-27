"""US9250420B2/embodiment-2: miniature camera lens, 5 elements, 2.35 mm, f/1.85. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 2.35 / 1.85

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.066, None),  # 1: stop
    (1.355, 0.22, (1.64, 23.3)),
    (1.245, 0.107, None),
    (INF, -0.021, None),
    (5.525, 0.426, (1.544, 55.9)),  # 5
    (-1.367, 0.03, None),
    (1.743, 0.24, (1.64, 23.3)),
    (1.151, 0.508, None),
    (-1.039, 0.467, (1.544, 55.9)),
    (-0.643, 0.03, None),  # 10
    (1.519, 0.387, (1.64, 23.3)),
    (0.728, 0.5, None),
    (INF, 0.21, (1.517, 64.2)),
    (INF, 0.334, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-5.2204, -1.6781e-02, -2.1924e-01, -2.8728e+00, 6.5278e+00, -5.8941e+00, 0.0, 0.0),
    3: (-2.1701, 9.9646e-03, -4.2942e-01, -1.617e+00, 2.3954e+00, -1.6654e+00, 0.0, 0.0),
    5: (-59.227, 2.0008e-01, 1.2686e-01, -8.422e-01, 1.2144e+00, 1.3747e+00, -3.0894e+00, 0.0),
    6: (-8.2015, -2.3417e-01, -2.589e+00, 2.7566e+01, -1.2839e+02, 3.1989e+02, -3.8998e+02, 1.8214e+02),
    7: (-6.9287, -2.0727e-01, 3.8683e-02, 2.6987e-01, -2.2462e+00, 5.9837e+00, -5.1797e+00, 0.0),
    8: (-1.2159, -3.2675e-01, 4.7764e-01, -1.346e+00, 2.5029e+00, -2.2353e+00, 6.7481e-01, 0.0),
    9: (-2.6049, 8.2421e-03, -3.0732e-01, 1.4376e+00, -4.0246e-01, -2.8297e+00, 3.669e+00, -1.444e+00),
    10: (-1.4619, 3.0612e-01, -1.0324e+00, 1.7225e+00, -9.9991e-01, 1.8866e-01, -1.6969e-02, 9.5685e-03),
    11: (-2.4926, -3.4755e-01, 3.7877e-01, -2.7077e-01, 1.2162e-01, -3.2421e-02, 4.6633e-03, -2.7843e-04),
    12: (-5.7416, -1.4344e-01, 1.1701e-01, -6.3879e-02, 2.023e-02, -3.5023e-03, 2.8971e-04, -8.1298e-06),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 5, 3: 7, 4: 9, 5: 11}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US9250420B2/embodiment-2")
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
