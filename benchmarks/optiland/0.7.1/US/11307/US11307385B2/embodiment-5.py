"""US11307385B2/embodiment-5: wide-angle lens, 4 elements, 0.93 mm, f/2.06. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
OBJECT_DISTANCE = 400.0
STOP = 3
EPD = 0.93 / 2.06

ROWS = [  # radius, thickness, (index, Abbe number)
    (-1.021, 0.268, (1.545, 56.1)),  # 1
    (-1.83, 0.743, None),
    (INF, 0.066, None),  # 3: stop
    (-6.575, 0.216, (1.584, 28.2)),
    (1.633, 0.057, None),  # 5
    (0.688, 0.744, (1.544, 56)),
    (-0.433, -0.224, None),
    (INF, 0.254, None),
    (3.667, 0.306, (1.68, 18.4)),
    (0.571, 0.43, None),  # 10
    (INF, 0.21, (1.517, 64.2)),
    (INF, 0.197, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (-12.489, 7.3943e-01, -9.9031e-01, 1.0581e+00, -6.2406e-01, 1.468e-01, 4.4414e-02, -2.7757e-02),
    2: (-28.509, 1.3534e+00, -1.96e+00, 3.4308e+00, -7.8171e+00, 2.0244e+01, -2.5907e+01, 1.1271e+01),
    4: (-22.051, -1.9047e+00, 6.4315e+00, -6.9181e+01, 6.4677e+01, 4.8706e+02, 0.0, 0.0),
    5: (3.1029, -3.7266e+00, 9.607e+00, 3.6021e+01, -7.4633e+02, 3.61e+03, -6.1634e+03, 0.0),
    6: (-2.6319, -1.5234e+00, 9.5611e+00, -3.594e+01, 7.4425e+01, -6.374e+01, 0.0, 0.0),
    7: (-5.7038, -1.4328e+00, 1.5245e+00, 1.8165e+01, -1.0054e+02, 2.1317e+02, -1.6601e+02, 0.0),
    9: (-85.724, 1.6017e+00, -2.9811e+01, 1.8735e+02, -7.3514e+02, 1.6867e+03, -1.9884e+03, 9.0556e+02),
    10: (-6.0486, -2.9254e-02, -4.0804e+00, 1.8985e+01, -4.7541e+01, 6.9842e+01, -5.4666e+01, 1.7309e+01),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 4, 3: 6, 4: 9}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, distance=INF, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US11307385B2/embodiment-5")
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
