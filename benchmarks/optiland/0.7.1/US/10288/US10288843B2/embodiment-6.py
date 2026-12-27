"""US10288843B2/embodiment-6: camera lens, 5 elements, 2.026 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 7
EPD = 2.026 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius, thickness, (index, Abbe number)
    (33.87427849, 1.086, (2.001, 29.13)),  # 1
    (9.692257937, 4.477, None),
    (-102.993592, 2.372, (1.565, 58)),
    (3.15264267, 3.332, None),
    (11.85209804, 22.998, (1.946, 17.98)),  # 5
    (19.69744595, 0.542, None),
    (INF, -0.485, None),  # 7: stop
    (6.262738052, 2.241, (1.497, 81.61)),
    (-10.38055983, 0.05, None),
    (12.25743473, 13.536, (1.565, 58)),  # 10
    (-4.068268967, 1.0, None),
    (INF, 0.85, (1.517, 64.13)),
    (INF, 0.022, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (43.76999, -5.54282e-07, -2.168209e-06, 2.535225e-08, -1.619395e-10),
    4: (-0.7946481, -1.392661e-03, -6.211069e-06, -4.638327e-08, -7.492735e-09),
    10: (-37.25463, 1.48961e-03, -2.885717e-04, 2.110022e-05, -9.821818e-07),
    11: (-6.872322, 3.022977e-03, -5.110123e-05, 2.811328e-06, -5.879899e-08),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 3, 3: 5, 4: 8, 5: 10}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US10288843B2/embodiment-6")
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
