"""Projection lens for a television tube, 141 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 10  # not given in the patent
EPD = 1.0  # no value depends on it
DISTANCE = 2833.533  # of the object

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (2.006105, 1.44901e-08, 3.95718e-12, 3.15827e-15, -1.70632e-18),
    2: (2.413907, 2.39421e-07, 2.70453e-11, 5.46727e-15, -1.73278e-18),
    9: (-50.0, -5.83927e-09, 3.58727e-12, 4.92108e-16, -4.81558e-19),
    10: (-50.0, -3.25849e-07, 4.15693e-11, -4.18493e-15, -2.87506e-20),
    11: (-2.406621, -8.01201e-07, -1.68711e-10, -1.17728e-13, 3.5939e-17),
    12: (-1.525986, -6.11013e-07, -2.91364e-10, -5.88215e-14, 2.45681e-17),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (142.016, 12.0, 1.492),  # 1
    (185.293, 27.448, None),
    (-266.803, 7.788, 1.5891),
    (-6147.631, 10.803, None),
    (184.97, 22.449, 1.5891),  # 5
    (-329.083, 22.054, None),
    (216.933, 17.285, 1.5891),
    (-1145.554, 1.37, None),
    (358.575, 10.5, 1.492),
    (3978.622, 46.156, None),  # 10
    (135.88, 6.3, 1.492),
    (217.847, 23.244, None),
    (-72.602, 4.0, 1.5168),
    (-87.095, 10.0, None),
    (-80.0, 3.5, 1.62),  # 15
    (INF, 15.0, 1.3997),
    (INF, 7.0, 1.5374),  # 17
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5642229A/embodiment-6")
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
out["bf"] = focus(lens)
out["p1_over_p0"] = None  # this program cannot calculate it
print(json.dumps(out))
