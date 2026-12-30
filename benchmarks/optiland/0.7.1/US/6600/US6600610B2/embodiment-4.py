"""Camera lens, 5 elements, 100 mm, f/3.3. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 5
EPD = 1.0  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (-0.218177, 5.278e-08, -6.4942e-11, 1.1524e-14, 3.1907e-19),
    4: (-0.037907, -4.8155e-07, -1.8429e-10, -4.6357e-15, 2.3947e-20),
    6: (0.427746, 4.1511e-07, -4.2052e-10, 4.9474e-15, 1.1689e-19),
    7: (0.079983, 3.1771e-06, -3.6556e-10, -2.1068e-15, 9.2389e-19),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (178.2976, 2.573, 1.51823),  # 1
    (33.1904, 4.6789, None),
    (29.5255, 10.0729, 1.49023),
    (239.8455, 24.5198, None),
    (INF, 12.8646, None),  # 5
    (-24.3565, 2.7793, 1.58364),
    (-214.4481, 0.0417, None),
    (380.3019, 10.2916, 1.713),
    (-30.779, 0.4528, None),
    (39.2748, 9.7256, 1.834),  # 10
    (34.0952, 87.036692, None),  # 11
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6600610B2/embodiment-4")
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


def focus(lens):
    """Paraxial, from the last row of the table."""
    y, u = lens.paraxial.marginal_ray()
    return -value(y[-2]) / value(u[-2])


out = {}
lens = build(ROWS)
out["f"] = focal_length(lens)
out["bf"] = focus(lens)
print(json.dumps(out))
