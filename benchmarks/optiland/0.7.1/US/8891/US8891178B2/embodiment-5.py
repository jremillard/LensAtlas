"""US8891178B2/embodiment-5: miniature camera lens, 4 elements, 4.89 mm, f/2.5. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial, IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 3
EPD = 4.89 / 2.5

ROWS = [  # radius, thickness, (index, Abbe number) or index
    (67.2948, 0.493, (1.537, 13.68)),  # 1
    (-8.2323, 0.15, None),
    (INF, 0.279, None),  # 3: stop
    (-1.57954, 1.199, 1.537),
    (-11.4499, 0.15, None),  # 5
    (1.67947, 2.489, 1.537),
    (-1.83703, 0.337, None),
    (-0.95864, 0.903, 1.622),
    (-1.9566, 2.0, None),
    (INF, 0.55, 1.51),  # 10
    (INF, 1.425, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    1: (-1.0, 5.79512e-02, 8.74987e-03, -1.01548e-02, 5.37865e-03, 0.0, 0.0),
    2: (-10.0, 1.255e-01, -2.21545e-02, 1.38117e-02, -1.51698e-03, 0.0, 0.0),
    4: (-3.63508, 7.53775e-02, -1.16018e-01, 8.56097e-02, -4.77544e-02, 1.22686e-02, -2.95524e-03),
    5: (-7.70917, -1.33309e-02, -2.5686e-02, 9.41193e-03, -1.91802e-03, 8.09642e-05, -2.0931e-05),
    6: (-2.58719, -7.68805e-03, 5.48246e-03, -1.42556e-03, 7.84866e-05, 0.0, 0.0),
    7: (-3.66408, 1.07487e-02, 2.44175e-03, -8.92276e-04, 7.64393e-05, 0.0, 0.0),
    8: (-2.01196, 3.29011e-02, -1.90408e-03, 3.73289e-04, -2.39258e-05, 0.0, 0.0),
    9: (-3.12498, 2.75782e-02, 1.37459e-03, 2.47918e-05, -2.37401e-05, 0.0, 0.0),
}  # fmt: skip

ELEMENTS = {2: 4, 3: 6, 4: 8}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US8891178B2/embodiment-5")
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
        if isinstance(glass, tuple):
            glass = AbbeMaterial(*glass, model="buchdahl")
        elif glass:
            glass = IdealMaterial(glass)
        lens.surfaces.add(
            index=i,
            radius=radius,
            thickness=thickness,
            material=glass or "air",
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
