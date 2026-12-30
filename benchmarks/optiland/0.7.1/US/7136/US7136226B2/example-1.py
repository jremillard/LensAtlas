"""Camera lens with a 2x front teleconverter. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 23
EPD = 1.0  # no value depends on it

ASPHERES = {  # surface: K, A2, A4
    3: (0.0, -2.5e-09, -1e-13),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (98.0, 8.55057, 1.5168),  # 1
    (458.8, 0.0, 10001.0),
    (458.8, 0.2, None),
    (94.92662, 12.51787, 1.497),
    (-218.68467, 0.88109, None),  # 5
    (-222.63964, 2.5, 1.84666),
    (-1693.4065, 40.92394, None),
    (-268.34918, 4.8733, 1.84666),
    (-55.70895, 2.0, 1.7725),
    (51.84267, 5.55324, None),  # 10
    (112.43514, 1.3, 1.84666),
    (46.604, 4.1, 1.788),
    (-1133.2893, 0.1, None),
    (33.85568, 3.15, 1.49782),
    (95.74872, 30.94475, None),  # 15
    (108.3076, 1.2, 1.804),
    (10.00677, 4.3, None),
    (-29.02213, 0.9, 1.72916),
    (21.5697, 1.7, 1.84666),
    (36.04176, 0.7, None),  # 20
    (22.21302, 2.1, 1.84666),
    (133.93904, 2.57196, None),
    (INF, 0.5, None),
    (19.02855, 3.05, 1.49782),
    (-26.30218, 0.2, None),  # 25
    (14.46962, 4.9, 1.757),
    (43.2842, 0.75, None),
    (-27.13969, 0.9, 1.68893),
    (15.23852, 1.4085, None),
    (28.7363, 0.9, 1.83481),  # 30
    (10.1303, 3.85, 1.51823),
    (-21.21893, 24.45608, None),
    (27.67335, 3.0, 1.804),
    (-78.346, 1.0, 1.84666),
    (103.67959, 5.56357, None),  # 35
    (INF, 2.76, 1.51633),
    (INF, 2.47, None),
    (INF, 0.5, 1.51633),
    (INF, 1.27448, None),  # 39
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7136226B2/example-1")
    lens.surfaces.add(index=0, thickness=distance)
    for i, (radius, thickness, index) in enumerate(table, start=1):
        extra = {}
        if i in ASPHERES:
            conic, *terms = ASPHERES[i]
            extra = {
                "surface_type": "even_asphere",
                "conic": conic,
                "coefficients": [*terms],  # starts with r^2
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
out["gamma"] = None  # this program cannot calculate it
print(json.dumps(out))
