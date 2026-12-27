"""US12271053B2/embodiment-7: wide-angle lens, 4 elements, 2.2 mm, f/2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 5
EPD = 2.2 / 2

ROWS = [  # radius, thickness, (index, Abbe number)
    (17.4819, 0.58, (1.787, 46.6)),  # 1
    (1.9868, 2.62, None),
    (3.036, 1.388, (1.787, 46.6)),
    (-6.9092, -0.038, None),
    (INF, 0.796, None),  # 5: stop
    (-2.4598, 1.074, (1.656, 18.4)),
    (-2.1898, 0.05, None),
    (10.823, 0.6, (1.535, 56)),
    (24.2594, 2.0, None),
    (INF, 0.7, (1.508, 64.2)),  # 10
    (INF, 0.479, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    6: (-3.05638, -4.56570428e-02, 3.22066478e-02, -5.67887654e-02, 6.43182893e-02, -3.44120941e-02, 7.14294012e-03),
    7: (-5.04947, -2.40658163e-02, 7.60385784e-03, -3.40526197e-03, 2.64156225e-03, -2.96319648e-04, -3.99248264e-05),
    8: (-10.3016, 1.67704309e-02, -1.28353215e-02, 3.02871736e-03, 4.29961528e-04, -1.80105307e-04, 1.43363133e-05),
    9: (63.2213, -1.46648873e-02, 6.59262729e-03, -3.39775642e-03, 1.0054222e-03, -8.38712319e-05, 1.31802517e-06),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 3, 3: 6, 4: 8}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US12271053B2/embodiment-7")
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
