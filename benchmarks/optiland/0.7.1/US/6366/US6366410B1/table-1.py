"""Lens that images the reticle masking blades, 4.444 times larger, 248 nm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.24833  # um
STOP = 7
EPD = 1.0  # no value depends on it
DISTANCE = 55.24  # of the object

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    6: (-0.00640071, 3.47156e-08, 8.02432e-14, -7.69512e-18, 1.57667e-22, 0.0),
    10: (0.00104108, 4.31697e-08, -5.64977e-14, -1.25201e-17, 4.86357e-22, 0.0),
    16: (0.00121471, -9.91033e-08, -1.3079e-12, -4.14621e-15, 2.00482e-18, -3.92671e-22),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (-38.258, 46.424, 1.50839),  # 1
    (-66.551, 0.633, None),
    (881.696, 45.341, 1.50839),
    (-190.791, 0.924, None),
    (374.111, 47.958, 1.50839),  # 5
    (-287.518, 222.221, None),
    (INF, 17.9, None),
    (INF, 79.903, None),
    (164.908, 52.35, 1.50839),
    (-1246.141, 27.586, None),  # 10
    (280.226, 19.58, 1.50839),
    (114.495, 133.941, None),
    (INF, 365.253, None),
    (-216.48, 12.551, 1.50839),
    (-113.446, 1.399, None),  # 15
    (-329.056, 10.797, 1.50839),
    (-552.687, 60.0, None),  # 17
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6366410B1/table-1")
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


def magnification(lens):
    return value(lens.paraxial.magnification())


out = {}
lens = build(ROWS, distance=DISTANCE)
out["magnification"] = abs(magnification(lens))
out["image"] = focus(lens)
out["length"] = None  # this program cannot calculate it
print(json.dumps(out))
