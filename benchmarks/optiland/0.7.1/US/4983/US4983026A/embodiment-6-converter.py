"""Camera lens, 7 elements, 53.5 mm, f/4. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 9
EPD = 1.0  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    7: (0.0, -9.9057e-06, -3.7897e-07, 1.9095e-08, 5.3082e-13, -9.869e-17),
    10: (0.0, 0.0001523, 5.7175e-06, -3.5672e-08, -6.1445e-12, -5.8938e-15),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (11.3, 5.0, 1.6968),  # 1
    (24.663, 1.52, None),
    (-47.034, 1.15, 1.6727),
    (10.029, 0.95, None),
    (17.534, 4.0, 1.757),  # 5
    (-17.534, 0.1, None),
    (-20.071, 1.3, 1.4914),
    (-91.526, 1.3, None),
    (INF, 1.8, None),
    (84.559, 2.0, 1.584),  # 10
    (-15.197, 1.0, None),
    (-9.375, 2.49, 1.5927),
    (-7.349, 6.5, 1.9006),
    (-25.307, 26.033, None),  # 14
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4983026A/embodiment-6-converter")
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
out["ratio"] = None  # this program cannot calculate it
print(json.dumps(out))
