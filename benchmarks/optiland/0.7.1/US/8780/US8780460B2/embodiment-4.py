"""US8780460B2/embodiment-4: miniature camera lens, 5 elements, 2.12 mm, f/2.2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 2.12 / 2.2

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.106, None),  # 1: stop
    (1.108, 0.314, (1.544, 55.9)),
    (1.547, 0.08, None),
    (0.917, 0.244, (1.544, 55.9)),
    (1.018, 0.178, None),  # 5
    (-11.586, 0.524, (1.544, 55.9)),
    (-0.584, 0.05, None),
    (-0.478, 0.262, (1.65, 21.4)),
    (-0.737, 0.05, None),
    (1.297, 0.373, (1.544, 55.9)),  # 10
    (0.626, 0.4, None),
    (INF, 0.2, (1.517, 64.2)),
    (INF, 0.259, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-0.032279, -5.6548e-02, 5.6567e-01, -2.5754e+00, 7.2142e+00, -1.2894e+01, -1.4193e+00, 0.0),
    3: (-20.192, -5.5303e-01, 9.4222e-01, -3.7227e+00, 1.3948e+00, -8.1168e+00, -1.0239e+01, 0.0),
    4: (-1.0959, -1.4501e+00, -2.5585e-02, -2.6121e+00, -1.502e+00, -1.2137e+01, -1.7379e+01, -5.5416e+01),
    5: (-0.99339, -2.9478e-01, -1.8357e+00, 1.5877e+00, 1.4332e+01, -4.9117e+01, 3.137e+01, 0.0),
    6: (-30.0, -3.847e-02, -7.5644e-01, 5.0118e+00, -5.8992e+00, -1.1412e+01, 3.826e+01, 0.0),
    7: (-2.3596, 7.478e-02, -9.2601e-01, 2.6869e+00, -5.5622e+00, 5.7106e+00, 7.2285e-01, 1.5225e+01),
    8: (-3.1826, 5.1557e-01, -9.7006e-01, 4.2016e+00, -1.7964e+01, 3.7156e+01, -4.0348e+01, -5.2384e-01),
    9: (-5.5694, -1.3518e-01, 1.9014e+00, -5.2751e+00, 8.8262e+00, -8.3489e+00, 3.7305e+00, -6.7666e-01),
    10: (-1.8419, -1.5935e+00, 3.9097e+00, -7.8812e+00, 1.0981e+01, -8.9555e+00, 3.8469e+00, 0.0),
    11: (-4.8705, -6.1311e-01, 1.2043e+00, -1.9542e+00, 2.0558e+00, -1.33e+00, 4.7708e-01, -7.1738e-02),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8, 5: 10}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US8780460B2/embodiment-4")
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
