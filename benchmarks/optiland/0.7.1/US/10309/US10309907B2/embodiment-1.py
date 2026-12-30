"""Mirror microscope objective for wafer inspection, NA 0.9, 150 nm, first four-mirror example. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 1
EPD = 0.62  # no value depends on it
DISTANCE = 149.547  # of the object

ASPHERES = {  # surface: K, A4, A6, A8
    2: (0.88479, 1.0314e-06, -7.3632e-11, 5.0828e-13),
    3: (-7.6649, -1.1499e-07, 6.5016e-12, 0.0),
    4: (40.8288, 5.4572e-06, 6.7763e-08, 0.0),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (-112.918, -74.677, "mirror"),  # 1
    (-39.52, 264.006, "mirror"),
    (-196.558, -169.232, "mirror"),
    (-97.42, 7450.505, "mirror"),  # 4
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US10309907B2/embodiment-1")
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
out["bf"] = focus(lens)
out["magnification"] = magnification(lens)
print(json.dumps(out))
