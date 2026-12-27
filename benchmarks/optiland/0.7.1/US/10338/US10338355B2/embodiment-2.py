"""US10338355B2/embodiment-2: miniature camera lens, 4 elements, 5.29 mm, f/2.2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 3
EPD = 5.29 / 2.2

ROWS = [  # radius, thickness, (index, Abbe number)
    (1.868, 0.814, (1.569, 30.2)),  # 1
    (4.693, 0.201, None),
    (INF, 0.718, None),  # 3: stop
    (-4.198, 0.45, (1.638, 20.4)),
    (-5.175, 0.292, None),  # 5
    (-2.053, 0.858, (1.638, 20.4)),
    (-1.299, 0.719, None),
    (-2.761, 0.445, (1.528, 55.8)),
    (6.719, 0.7, None),
    (INF, 0.4, (1.51, 64.2)),  # 10
    (INF, 0.659, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (-0.73891, 1.6899e-02, 2.7046e-03, 1.0578e-03, -1.5051e-03, 1.9541e-03, -8.788e-04, 0.0),
    2: (-72.087, 8.105e-02, -9.8188e-02, 8.9977e-02, -5.4113e-02, 1.2343e-02, 0.0, 0.0),
    4: (10.334, -8.6527e-02, 3.3786e-02, -1.0893e-01, 1.3072e-01, -4.519e-02, 0.0, 0.0),
    5: (-2.6464, -8.1472e-02, 2.0949e-02, 1.6227e-02, -4.3577e-02, 4.2891e-02, -1.1321e-02, 0.0),
    6: (0.18525, -1.6127e-02, 6.4768e-02, -5.9831e-03, -3.4749e-02, 2.4229e-02, -4.6441e-03, 0.0),
    7: (-4.1809, -1.1507e-01, 1.2222e-01, -7.4934e-02, 3.4251e-02, -1.1976e-02, 2.5363e-03, -2.258e-04),
    8: (-4.0568, 1.3016e-01, -7.1639e-02, 2.2199e-02, -4.1194e-03, 4.0622e-04, -1.5952e-05, 2.3792e-08),
    9: (4.4934, 1.5359e-02, -1.6427e-02, 4.4071e-03, -6.6584e-04, 5.1909e-05, -1.9046e-06, 0.0),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 4, 3: 6, 4: 8}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US10338355B2/embodiment-2")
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
