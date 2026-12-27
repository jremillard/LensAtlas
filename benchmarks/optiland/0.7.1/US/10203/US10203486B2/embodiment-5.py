"""US10203486B2/embodiment-5: miniature camera lens, 6 elements, 3.326 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 7
EPD = 3.326 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius, thickness, (index, Abbe number)
    (53.27333908, 5.049, (1.544, 55.96)),  # 1
    (4.620825358, 7.728, None),
    (-6.444926741, 5.836, (1.544, 55.96)),
    (-8.700162652, 0.589, None),
    (18.56520374, 3.538, (1.63, 24.67)),  # 5
    (-1514.541561, 3.393, None),
    (INF, 0.5, None),  # 7: stop
    (7.96464892, 4.768, (1.535, 56.13)),
    (-5.667470544, 0.582, None),
    (-5.196659282, 1.0, (1.643, 22.47)),  # 10
    (-49.6050384, 1.632, None),
    (6.282648769, 3.329, (1.535, 56.13)),
    (47.92012226, 0.986, None),
    (INF, 1.0, (1.517, 64.13)),
    (INF, 0.996, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6
    1: (-4.485345, 1.446209e-05, -4.467507e-08),
    2: (-0.1614099, 2.993064e-05, -6.940177e-07),
    3: (0.0, 4.353085e-04, 2.584091e-06),
    4: (0.0, -5.846935e-05, 0.0),
    5: (0.0, -1.853708e-04, 0.0),
    6: (-38.65135, 1.937483e-04, 0.0),
    8: (-0.4477662, 2.219277e-04, 0.0),
    9: (0.0, 5.432574e-04, 0.0),
    10: (0.0, 5.527727e-04, 0.0),
    11: (0.0, 3.759877e-04, 0.0),
    12: (0.0, -1.846794e-04, 0.0),
    13: (0.0, 3.373961e-04, 0.0),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 3, 3: 5, 4: 8, 5: 10, 6: 12}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US10203486B2/embodiment-5")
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
