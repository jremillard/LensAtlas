"""Relay for a rigid endoscope with a long lens made of water, 1:1, NA 0.0565. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 5
EPD = 1.0  # no value depends on it
DISTANCE = 3.126  # of the object

ASPHERES = {  # surface: K
    4: (0.1793639,),
    6: (0.1793639,),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (57.321, 1.0, 1.59501),  # 1
    (-6.978, 26.674, 1.33447),
    (-3.505, 1.0, 1.59501),
    (-5.534, 0.1, None),
    (INF, 0.1, None),  # 5
    (5.534, 1.0, 1.59501),
    (3.505, 26.674, 1.33447),
    (6.978, 1.0, 1.59501),
    (-57.321, 3.126, None),  # 9
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5892625A/embodiment-9")
    lens.surfaces.add(index=0, thickness=distance)
    for i, (radius, thickness, index) in enumerate(table, start=1):
        extra = {}
        if i in ASPHERES:
            extra = {"conic": ASPHERES[i][0]}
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
print(json.dumps(out))
