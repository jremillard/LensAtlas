"""US12791833B2/example-2: camera lens, 11 elements, 6.29 mm, f/5.6. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 12
EPD = 6.29 / 5.6

ROWS = [  # radius, thickness, (index, Abbe number)
    (9.5156, 1.0, (1.51633, 64.14)),  # 1
    (5.1659, 0.25, None),
    (4.1279, 1.0002, (1.51633, 64.06)),
    (2.2837, 1.903, None),
    (-19.3306, 1.0098, (1.43875, 94.66)),  # 5
    (6.9425, 2.1446, (1.90525, 35.04)),
    (-22.2642, 0.1, None),
    (40.5993, 1.0, (1.59551, 39.24)),
    (4.6713, 0.263, None),
    (7.8846, 2.1133, (1.95375, 32.32)),  # 10
    (INF, 0.1001, None),
    (INF, 0.4191, None),  # 12: stop
    (15.9567, 2.3703, (1.71299, 53.87)),
    (-6.5586, 0.0999, None),
    (-54.9608, 0.9999, (1.89286, 20.36)),  # 15
    (6.6087, 0.3433, None),
    (24.7972, 4.508, (1.497, 81.54)),
    (-4.034, 0.7498, (1.89286, 20.36)),
    (-6.6989, 0.779, None),
    (16.1016, 2.4329, (1.95906, 17.47)),  # 20
    (-60.3974, 1.0, None),
    (INF, 1.0, (1.51633, 64.14)),
    (INF, 3.3876, None),
]

ASPHERES = {  # surface: K, A3, A4, ... A20
    3: (-1.0, -1.5987212e-18, -1.6858806e-03, 1.8019786e-04, -9.7623796e-06, -1.8753117e-06, 2.2582364e-07, 9.3158281e-09, -1.6957002e-09, -3.0409698e-11, 6.8745736e-12, 6.3385513e-14, -1.6466085e-14, -8.1640098e-17, 2.3307265e-17, 5.9544377e-20, -1.8042887e-20, -1.8932964e-23, 5.8914214e-24),
    4: (-1.0, -3.126388e-17, 6.6026666e-04, 1.9642132e-04, 3.8672113e-05, -9.6943542e-06, -6.0189559e-07, 5.9549702e-08, 4.0553065e-09, -2.1777701e-10, -1.5509264e-11, 4.981115e-13, 3.5825001e-14, -6.9478428e-16, -4.9531964e-17, 5.3940382e-19, 3.7780891e-20, -1.7836713e-22, -1.2237431e-23),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US12791833B2/example-2")
lens.surfaces.add(index=0, thickness=INF)
for i, (radius, thickness, glass) in enumerate(ROWS, start=1):
    extra = {}
    if i in ASPHERES:
        conic, *terms = ASPHERES[i]
        extra = {
            "surface_type": "odd_asphere",
            "conic": conic,
            "coefficients": [0.0, 0.0, *terms],  # starts with r^1
        }
    lens.surfaces.add(
        index=i,
        radius=radius,
        thickness=thickness,
        material=AbbeMaterial(*glass, model="buchdahl") if glass else "air",
        is_stop=i == STOP,
        **extra,
    )
lens.surfaces.add(index=len(ROWS) + 1)
lens.set_aperture("EPD", EPD)
lens.fields.set_type("angle")
lens.fields.add(y=0)
lens.wavelengths.add(WAVELENGTH, is_primary=True)


def paraxial_focus(lens):
    """Distance from the last surface of the table, for light parallel to the axis."""
    y, u = lens.paraxial.marginal_ray()
    return -value(y[-2]) / value(u[-2])


out = {"f": value(lens.paraxial.f2())}
# From surface 21, the last one with power, with the plates as thickness / index.
out["bf"] = paraxial_focus(lens) + (
    sum(t / (glass[0] if glass else 1) for _, t, glass in ROWS[20:-1])
)
print(json.dumps(out))
