"""Wide projection lens with two groups far apart, table 3. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 9
EPD = 0.53  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (0.0, 6.64015e-06, -3.56449e-09, 1.18344e-12, -9.73954e-17),
    2: (0.0, -7.77681e-07, 6.41805e-09, -1.23508e-11, 3.13638e-15),
    3: (0.0, -7.05832e-06, 2.52548e-09, -2.72325e-13, 1.72113e-16),
    4: (0.0, -1.64658e-06, 3.82232e-09, -1.22384e-12, 7.94269e-15),
    13: (0.0, -6.83769e-07, -3.25706e-09, 6.38592e-12, -5.40434e-15),
    14: (0.0, 2.66751e-06, -2.39591e-09, 5.30429e-12, -4.29706e-15),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (-329.317, 5.5, 1.492),  # 1
    (38.141, 16.157, None),
    (157.637, 5.5, 1.492),
    (82.975, 10.458, None),
    (-124.47, 3.5, 1.603),  # 5
    (61.627, 32.645, None),
    (108.304, 6.88, 1.923),
    (INF, 96.448, None),
    (INF, 0.867, None),
    (96.969, 14.956, 1.497),  # 10
    (-46.354, 3.5, 1.806),
    (115.154, 1.488, None),
    (106.63, 11.321, 1.492),
    (-76.609, 0.1, None),
    (INF, 11.403, 1.603),  # 15
    (-66.319, 4.5, 1.755),
    (INF, 16.876, 1.603),
    (-55.738, 0.1, None),
    (105.067, 14.44, 1.67),
    (-124.434, 4.0, None),  # 20
    (INF, 30.741, 1.517),
    (INF, 1.034, None),
    (INF, 27.184, 1.517),
    (INF, 1.843, None),
    (INF, 0.675, 1.523),  # 25
    (INF, 0.001, None),  # 26
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6188523B1/table-3")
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


def focus(lens):
    """Paraxial, from the last row of the table."""
    y, u = lens.paraxial.marginal_ray()
    return -value(y[-2]) / value(u[-2])


out = {}
lens = build(ROWS)
out["bf"] = focus(lens)
print(json.dumps(out))
