"""US9588320B1/embodiment-2: miniature camera lens, 6 elements, 3.145 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 7
EPD = 3.145 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius, thickness, (index, Abbe number)
    (54.84844558, 2.833, (1.723, 37.99)),  # 1
    (8.766898202, 6.56, None),
    (-25.95359571, 2.259, (1.565, 58)),
    (7.848619572, 4.037, None),
    (61.93181546, 3.281, (1.904, 31.32)),  # 5
    (-17.09179452, 11.383, None),
    (INF, -0.259, None),  # 7: stop
    (6.990367353, 2.236, (1.565, 58)),
    (-10.58231944, 0.533, None),
    (-163.3075758, 0.917, (1.65, 21.4)),  # 10
    (4.853016038, 0.852, None),
    (4.681969379, 4.914, (1.565, 58)),
    (895.826502, 1.0, None),
    (INF, 0.85, (1.517, 64.13)),
    (INF, 2.668, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (0.05353503, -5.497483e-05, -4.195174e-07, -1.3633e-09, 2.593e-11),
    4: (-0.1239962, -5.198869e-06, -3.396746e-06, -2.844401e-08, -1.6314e-10),
    8: (-1.19064, 3.807807e-04, 1.980718e-05, -1.059528e-06, 2.189356e-08),
    9: (-22.26796, -3.995256e-04, 1.438412e-05, -3.794477e-07, 1.017924e-08),
    10: (-50.00103, -9.664339e-04, 1.820277e-06, 2.757532e-06, -6.801903e-08),
    11: (-3.989494, 5.610474e-05, 2.109201e-05, 1.917188e-06, -2.98304e-09),
    12: (-0.702459, -1.037912e-03, 2.422515e-05, -1.36966e-07, -3.54267e-09),
    13: (50.0, 1.062369e-03, 1.166398e-05, -3.215606e-07, -1.989203e-08),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 3, 3: 5, 4: 8, 5: 10, 6: 12}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US9588320B1/embodiment-2")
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
