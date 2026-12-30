"""Mirror microscope objective for wafer inspection, NA 0.9, 150 nm, second four-mirror example. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 2
EPD = 0.7  # no value depends on it
DISTANCE = 142.809  # of the object

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    3: (-0.55643, -2.269613082257e-08, -9.043706072685e-13, 1.288910457562e-17, -1.265943925006e-20, 1.897808926864e-24),
    4: (-1.9344, -6.359909842683e-06, -3.570367762141e-08, 9.202040134423e-11, -6.123361262297e-13, 1.21740713942e-15),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (-111.963, -74.677, "mirror"),  # 1
    (-26.787, 180.415, "mirror"),
    (-120.101, -90.363, "mirror"),
    (20.209, 8370.089, "mirror"),  # 4
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US10309907B2/embodiment-2")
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


out = {}
lens = build(ROWS, distance=DISTANCE)
out["bf"] = focus(lens)
print(json.dumps(out))
