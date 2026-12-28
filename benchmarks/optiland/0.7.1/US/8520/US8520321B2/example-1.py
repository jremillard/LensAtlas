"""US8520321B2/example-1: miniature camera lens, 4 elements, 3.689 mm, f/2.44. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 3.689 / 2.44

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.1, None),  # 1: stop
    (2.00231, 0.835, (1.535, 56.3)),
    (-3.79955, 0.046, None),
    (-14.6265, 0.399, (1.614, 25.6)),
    (2.93532, 0.605, None),  # 5
    (-4.74116, 0.745, (1.535, 56.3)),
    (-1.07515, 0.229, None),
    (7.36567, 0.516, (1.535, 56.3)),
    (1.02437, 0.265, None),
    (INF, 0.1, (1.52, 64.2)),  # 10
    (INF, 0.869, None),
]

ASPHERES = {  # surface: K, A3, A4, ... A18
    2: (0.336685, 0.0, -2.0807e-02, 0.0, -3.9541e-02, 0.0, 4.4012e-02, 0.0, -5.8759e-02, 0.0, 1.8339e-02, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    3: (0.23868, 0.0, -1.7483e-02, 0.0, 1.885e-02, 0.0, 3.8566e-02, 0.0, -6.3591e-02, 0.0, 1.1704e-02, 0.0, 0.0, 0.0, 9.588e-03, 0.0, -9.119e-03),
    4: (-5.28891, 3.967e-03, -2.3964e-02, -1.48e-04, 1.8016e-02, 4.4661e-02, 7.0358e-02, -5.8581e-02, -1.6542e-02, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    5: (-0.825023, 9.661e-03, -1.9778e-02, 5.4322e-02, -2.5593e-02, -3.3443e-02, 4.6107e-02, 3.4257e-02, -2.6803e-02, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    6: (0.971101, 5.741e-03, 6.5361e-02, -6.7718e-02, 1.3474e-02, 8.226e-03, -6.12e-04, 2.215e-03, -4.574e-03, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    7: (-3.66468, -3.088e-03, -6.235e-02, 8.7861e-02, -1.20656e-01, 6.9525e-02, -1.659e-03, 1.2321e-02, -9.63e-03, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    8: (-10.0, -3.1081e-02, -1.63997e-01, 7.0842e-02, -1.2504e-02, 1.5874e-02, 4.29e-04, -5.028e-03, 1.165e-03, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    9: (-6.36825, 5.7652e-02, -2.37382e-01, 1.68737e-01, -4.1728e-02, -1.0708e-02, 8.474e-03, -1.662e-03, 6.7e-05, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US8520321B2/example-1")
    lens.surfaces.add(index=0, thickness=INF)
    for i, (radius, thickness, glass) in enumerate(table, start=1):
        extra = {}
        number = first + i - 1  # in the lens
        if number in ASPHERES:
            conic, *terms = ASPHERES[number]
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
