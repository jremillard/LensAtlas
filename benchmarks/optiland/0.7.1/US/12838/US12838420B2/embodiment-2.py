"""Wide-angle lens, 3 elements, 0.43 mm, f/3.3. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 3
EPD = 0.022  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    1: (-7.57514, 0.92637, -11.248, 28.992, -21.71, 0.0, 0.0),
    2: (-0.791975, 6.7611, -79.528, 2354.7, -38197.0, 206650.0, 0.0),
    4: (-0.100458, -3.6731, 41.09, -872.15, 12845.0, -63390.0, 0.0),
    5: (-0.814275, 38.417, -911.2, 15727.0, -166550.0, 952180.0, -1944300.0),
    6: (-1.96399, 30.066, -977.75, 18022.0, -216510.0, 1394300.0, -3535600.0),
    7: (5.15868, 1.49, -30.504, 156.53, -240.93, 0.0, 0.0),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (0.9615, 0.13, 1.544),  # 1
    (0.2471, 0.42, None),
    (INF, 0.08, None),
    (0.438, 0.411, 1.544),
    (-0.2064, 0.04, None),  # 5
    (-0.5259, 0.332, 1.697),
    (0.965, 0.11, None),
    (INF, 0.15, 1.517),
    (INF, 0.1431, None),  # 9
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US12838420B2/embodiment-2")
    lens.surfaces.add(index=0, thickness=distance)
    for i, (radius, thickness, index) in enumerate(table, start=1):
        extra = {}
        if i in ASPHERES:
            conic, *terms = ASPHERES[i]
            extra = {
                "surface_type": "even_asphere",
                "conic": conic,
                "coefficients": [0.0, *terms],  # starts with r^2
            }
        lens.surfaces.add(
            index=i,
            radius=radius,
            thickness=thickness,
            material=IdealMaterial(index) if index else "air",
            is_stop=i == min(STOP, len(table)),
            **extra,
        )
    lens.surfaces.add(index=len(table) + 1)
    lens.set_aperture("EPD", EPD)
    lens.fields.set_type("angle")
    lens.fields.add(y=0)
    lens.wavelengths.add(WAVELENGTH, is_primary=True)
    return lens


def focal_length(lens):
    return value(lens.paraxial.f2())


out = {}
lens = build(ROWS)
out["f"] = focal_length(lens)
print(json.dumps(out))
