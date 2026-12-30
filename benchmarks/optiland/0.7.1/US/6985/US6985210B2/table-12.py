"""Lithography lens with six mirrors for extreme ultraviolet light, NA 0.2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 2
EPD = 1.0  # no value depends on it
DISTANCE = 557.6116  # of the object

ASPHERES = {  # surface: K, A6, A8, A10
    1: (441.00807, -3.49916e-16, 1.27478e-19, -3.37021e-25),
    2: (-5.032907, -6.95852e-15, -7.53236e-20, -2.74751e-24),
    3: (0.913039, -1.601e-15, -9.5385e-20, 1.30729e-26),
    4: (0.038602, 2.48925e-18, -5.29046e-24, -4.37117e-31),
    5: (7.253316, -5.70008e-13, -9.32236e-17, -6.09046e-21),
    6: (0.150957, 1.30822e-15, 1.86627e-20, 5.08158e-25),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (6308.7502365781, -473.5521, "mirror"),  # 1
    (1111.9512520571, 664.0351, "mirror"),
    (530.2845506899, -589.6543, "mirror"),
    (924.6673509205, 1073.4448, "mirror"),
    (371.6532623723, -276.2668, "mirror"),  # 5
    (355.8262998335, 335.2668, "mirror"),  # 6
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6985210B2/table-12")
    lens.surfaces.add(index=0, thickness=distance)
    for i, (radius, thickness, index) in enumerate(table, start=1):
        extra = {}
        if i in ASPHERES:
            conic, *terms = ASPHERES[i]
            extra = {
                "surface_type": "even_asphere",
                "conic": conic,
                "coefficients": [0.0, 0.0, *terms],  # starts with r^2
            }
        lens.surfaces.add(
            index=i,
            radius=radius,
            thickness=thickness,
            material="mirror" if index == "mirror" else IdealMaterial(index) if index else "air",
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
out["na_image"] = None  # this program cannot calculate it
print(json.dumps(out))
