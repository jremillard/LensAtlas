"""US12105355B2/table-20: camera lens, 9 elements, 5.3 mm, f/3. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 9
EPD = 5.3 / 3

ROWS = [  # radius, thickness, (index, Abbe number)
    (21.13, 0.8, (1.91, 35.25)),  # 1
    (6.81, 1.8, None),
    (9.08, 0.7, (1.88, 40.77)),
    (5.4, 4.96, None),
    (-7.78, 3.11, (1.52, 64.05)),  # 5
    (-6.31, 0.1, None),
    (6.67, 2.11, (1.71, 29.67)),
    (10.14, 3.0, None),
    (INF, 0.1, None),  # 9: stop
    (13.09, 1.41, (1.5, 81.61)),  # 10
    (-9.24, 0.5, None),
    (19.36, 2.28, (1.5, 81.61)),
    (-5.01, 0.6, (1.85, 23.78)),
    (-23.86, 0.61, None),
    (-6.65, 1.12, (1.81, 40.25)),  # 15
    (-5.25, 0.93, None),
    (-5.47, 0.8, (1.85, 23.78)),
    (-9.02, 2.0, None),
    (INF, 0.3, (1.52, 64.17)),
    (INF, 2.08, None),  # 20
    (INF, 0.5, (1.52, 64.17)),
    (INF, 1.2, None),
]

ASPHERES = {  # surface: K, A4, A6, A8
    5: (1.078, 7.67e-04, -5.67e-05, 1.85e-06),
    6: (0.0, 1.64e-04, 7.15e-06, 2.14e-07),
    7: (0.0, -7.08e-04, -6.32e-07, 3.05e-06),
    8: (0.0, -5.78e-04, -1.26e-05, 8.43e-06),
    15: (0.0, 2.31e-04, 1.31e-04, 1.85e-07),
    16: (0.0, 8.07e-04, 6.72e-05, 3.66e-06),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 3, 3: 5, 4: 7, 5: 10, 6: 12, 7: 13, 8: 15, 9: 17}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US12105355B2/table-20")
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


def paraxial_focus(lens):
    """Distance from the last surface of the table, for light parallel to the axis."""
    y, u = lens.paraxial.marginal_ray()
    return -value(y[-2]) / value(u[-2])


lens = build(ROWS, EPD)
out = {"f": value(lens.paraxial.f2())}
# From surface 18, the last one with power.
out["bf"] = paraxial_focus(lens) + sum(thickness for _, thickness, _ in ROWS[17:-1])
for number, front in ELEMENTS.items():
    radius, thickness, _ = ROWS[front]  # the rear surface, with air behind it
    pair = [ROWS[front - 1], (radius, thickness, None)]
    out[f"f_element{number}"] = value(build(pair, 0.1, first=front, stop=1).paraxial.f2())
print(json.dumps(out))
