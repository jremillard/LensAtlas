"""Camera lens, 4 elements, 4.41 mm, f/2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 3
EPD = 0.22  # no value depends on it

ASPHERES = {  # surface: K, A3, A4, A5, A6, A7, A8, A9, A10
    4: (-4.34361362, -0.004232696615, 0.007072232873, -0.003018643254, -0.000642487616, 0.001622824097, -0.0007962610231, 0.0001756520284, -1.474234856e-05),
    5: (-9.647964969, -0.0008152648161, -0.00669536287, 0.004426437184, -0.0005336337911, -0.001429284868, 0.001181065962, -0.000368826063, 4.324574741e-05),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (-200.0, 0.9, 1.48749),  # 1
    (2.5907, 2.792, None),
    (INF, 2.187, None),
    (8.0847, 3.0, 1.864),
    (-5.7337, 0.571, None),  # 5
    (-15.1508, 1.5, 1.92286),
    (7.3593, 2.0, 1.51823),
    (-6.5795, 5.556, None),
    (INF, 0.45, 1.5168),
    (INF, 0.5, None),  # 10
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF, first=1):
    """first: number of the first row in the lens."""
    lens = Optic("US8508862B2/example-6")
    lens.surfaces.add(index=0, thickness=distance)
    for i, (radius, thickness, index) in enumerate(table, start=1):
        extra = {}
        if first + i - 1 in ASPHERES:
            conic, *terms = ASPHERES[first + i - 1]
            extra = {
                "surface_type": "odd_asphere",
                "conic": conic,
                "coefficients": [0.0, 0.0, *terms],  # starts with r^1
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
radius, thickness, index = ROWS[0]
out["f_1"] = focal_length(build([(radius, thickness, index), (ROWS[1][0], 0.0, None)], first=1))
print(json.dumps(out))
