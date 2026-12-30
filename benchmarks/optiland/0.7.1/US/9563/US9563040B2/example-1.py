"""Endoscope objective, 7 elements, 0.569 mm, f/5. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 9
EPD = 0.03  # no value depends on it
DISTANCE = 4.878144  # of the object

ASPHERES = {  # surface: K, A4, A6, A8, A10
    5: (0.0, 0.181585, -0.17099, 0.0292551, 0.0350339),
    6: (-0.484012, 0.0356447, 0.0300682, -0.0261528, 0.00609574),
    16: (0.0, 0.0413814, 0.00353986, 0.0553823, -0.0364465),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (INF, 0.286885, 1.883),  # 1
    (0.82194, 0.483607, None),
    (INF, 0.475288, 1.9591),
    (-2.70744, 0.081967, None),
    (-7.77656, 0.803279, 1.5163),  # 5
    (1.5336, 0.327869, None),
    (INF, 0.491803, 1.816),
    (INF, 0.02459, None),
    (INF, 0.0, None),
    (12.29508, 0.948401, 1.816),  # 10
    (-4.56082, 0.081967, None),
    (2.62295, 1.270492, 1.7292),
    (-1.77686, 0.327869, 1.9591),
    (-4.72357, 0.183674, None),
    (4.2934, 1.02459, 1.8061),  # 15
    (-4.64897, 0.491803, None),
    (INF, 0.737705, 1.5163),
    (INF, 0.57377, 1.5163),
    (INF, 0.0, None),  # 19
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US9563040B2/example-1")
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
lens = build(ROWS, distance=DISTANCE)
out["image"] = focus(lens)
print(json.dumps(out))
