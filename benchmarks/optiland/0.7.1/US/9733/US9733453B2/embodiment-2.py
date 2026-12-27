"""US9733453B2/embodiment-2: miniature camera lens, 6 elements, 4.1 mm, f/2.28. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 4.1 / 2.28

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.273, None),  # 1: stop
    (1.588, 0.526, (1.544, 55.9)),
    (8.559, 0.087, None),
    (3.579, 0.26, (1.65, 21.4)),
    (2.053, 0.417, None),  # 5
    (-7.649, 0.422, (1.544, 55.9)),
    (-2.836, 0.04, None),
    (100.0, 0.28, (1.544, 55.9)),
    (15.161, 0.339, None),
    (-1.022, 0.28, (1.65, 21.4)),  # 10
    (-1.353, 0.14, None),
    (1.639, 0.982, (1.535, 55.7)),
    (1.54, 0.55, None),
    (INF, 0.183, (1.517, 64.2)),
    (INF, 0.526, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-0.016796, 5.2509e-03, 3.7251e-03, -3.0059e-03, 1.292e-03, 3.3335e-03, -5.64383e-03, 0.0),
    3: (-30.0, -6.0541e-02, 8.0994e-02, -6.4321e-02, 1.766e-02, 1.5172e-02, -1.58654e-02, 0.0),
    4: (-8.8579, -1.0272e-01, 1.1809e-01, -4.9414e-02, -3.6747e-02, 6.4754e-02, -2.52473e-02, 0.0),
    5: (-5.1744, 2.3206e-02, 4.1835e-02, 3.7705e-02, -7.0872e-02, 6.0922e-02, 3.34424e-03, 0.0),
    6: (-23.561, -2.3496e-02, -5.2821e-02, 7.9653e-02, -9.342e-02, 6.9484e-02, 0.0, 0.0),
    7: (-1.2975, -2.4413e-02, -4.3946e-02, 1.5648e-02, 4.4518e-03, 1.3371e-02, 0.0, 0.0),
    8: (-30.0, -9.9209e-02, -1.2426e-02, 1.0115e-04, 4.9664e-03, 4.9529e-03, 3.1699e-03, -7.0718e-03),
    9: (-1.0, -7.6957e-02, -9.33e-04, 8.3727e-03, 1.8768e-03, -2.8641e-03, 8.5286e-05, 0.0),
    10: (-5.3021, -3.1285e-02, 1.2759e-03, 2.7806e-02, -9.5256e-03, 2.2363e-04, 3.2621e-04, -7.2793e-05),
    11: (-1.0882, 8.0519e-02, -2.5065e-02, 1.0912e-02, 2.2738e-03, -7.3463e-04, -4.1517e-04, 9.2219e-05),
    12: (-12.884, -9.4714e-02, 4.053e-02, -2.0735e-02, 8.2539e-03, -1.8288e-03, 2.0551e-04, -9.2819e-06),
    13: (-6.9522, -4.4798e-02, 1.3103e-02, -4.4092e-03, 9.7971e-04, -1.3552e-04, 1.0562e-05, -3.5436e-07),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8, 5: 10, 6: 12}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US9733453B2/embodiment-2")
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
