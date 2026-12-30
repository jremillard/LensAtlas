"""Camera lens, 7 elements, 23.937 mm, f/2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 6
EPD = 1.0  # no value depends on it

ASPHERES = {  # surface: K, A3, A4, A5, A6, A7, A8, A9, A10
    7: (-1.0929581, -8.451916e-06, -0.0002119101, 5.6798983e-06, -7.0157173e-07, 1.3737124e-06, -2.1954871e-08, -2.1846907e-08, -2.1154325e-10),
    8: (-1.1745065, -0.00024270428, 0.00023731586, -5.079552e-06, 1.1618334e-06, 1.8827274e-06, 1.1480476e-08, -2.121393e-08, -4.325905e-10),
    11: (-1.8035202, -0.00016985406, 0.00010612901, 9.1805384e-06, -9.6058596e-07, -3.2069339e-07, 2.3120167e-08, 1.8683996e-09, -4.2183078e-10),
    12: (-0.2529906, 0.00060265826, 0.00040221423, 6.0797677e-05, -3.5940695e-06, -9.738237e-07, 3.9598525e-08, 1.0416038e-08, -6.4297235e-10),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (-26.9469, 0.71, 1.6727),  # 1
    (11.5703, 2.819, 1.883),
    (45.7265, 0.1, None),
    (12.4277, 3.186, 1.804),
    (-897.7756, 1.348, None),  # 5
    (INF, 1.148, None),
    (-94.2361, 1.0, 1.68893),
    (117.2886, 1.456, None),
    (-58.832, 4.493, 1.72916),
    (-10.235, 0.6, None),  # 10
    (-5.9747, 1.315, 1.49023),
    (-7.265, 4.512, None),
    (-9.6408, 1.189, 1.59551),
    (-41.8759, 9.20715, None),  # 14
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7227694B2/embodiment-1")
    lens.surfaces.add(index=0, thickness=distance)
    for i, (radius, thickness, index) in enumerate(table, start=1):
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
print(json.dumps(out))
