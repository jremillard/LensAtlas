"""US6674582B2/example-8: microscope zoom objective, 20 elements. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 18

POSITIONS = {  # numerical aperture at the object, object distance, d18, d24, d29
    1: (0.025, 157.0375, 0.49981, 9.71567, 94.04392),
    2: (0.02, 157.0375, 12.48916, 6.64372, 85.12652),
    3: (0.015, 157.0375, 18.48428, 0.5, 85.27516),
}


def rows(d18, d24, d29):
    """Radius, thickness, index."""
    return [
        (-40.6619, 3.0298, 1.6445),  # 1
        (50.71, 6.0238, 1.834),
        (-84.3099, 0.6973, None),
        (102.8477, 3.4742, 1.8061),
        (37.5679, 7.7321, 1.48749),  # 5
        (-68.7541, d29, None),
        (26.524, 3.7885, 1.48749),
        (-21.5549, 2.5, 1.7185),
        (-129.6035, 0.1, None),
        (28.0274, 2.5, 1.497),  # 10
        (-78.0384, d24, None),
        (448.6151, 2.0, 1.80518),
        (-10.7098, 1.0, 1.51823),
        (13.2227, 1.3273, None),
        (-9.636, 1.5, 1.7552),  # 15
        (-11.6867, 1.0, 1.741),
        (27.4001, d18, None),
        (INF, 1.9017, None),
        (925.4498, 2.019, 1.497),
        (-33.2709, 1.481, None),  # 20
        (80.5901, 3.6657, 1.43875),
        (-8.6252, 1.5, 1.83481),
        (-23.1461, 0.1, None),
        (18.2582, 2.3452, 1.497),
        (-746.8201, 0.1, None),  # 25
        (11.1689, 5.655, 1.497),
        (-12.6434, 1.6507, 1.788),
        (-148.971, 0.1163, None),
        (11.095, 2.9273, 1.56907),
        (-38.8113, 0.1, None),  # 30
        (6.9892, 4.2136, 1.48749),
        (-6.0798, 1.0, 1.834),
        (12.2497, 1.0793, None),
        (INF, 0.17, 1.521),
        (INF, 0.0, None),  # 35
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, na, distance):
    lens = Optic("US6674582B2/example-8")
    lens.surfaces.add(index=0, thickness=distance)
    for i, (radius, thickness, index) in enumerate(table, start=1):
        lens.surfaces.add(
            index=i,
            radius=radius,
            thickness=thickness,
            material=IdealMaterial(index) if index else "air",
            is_stop=i == STOP,
        )
    lens.surfaces.add(index=len(table) + 1)
    lens.set_aperture("objectNA", na)
    lens.fields.set_type("angle")
    lens.fields.add(y=0)
    lens.wavelengths.add(WAVELENGTH, is_primary=True)
    return lens


out = {}
for position, (na, distance, *spaces) in POSITIONS.items():
    lens = build(rows(*spaces), na, distance)
    out[f"m_{position}"] = abs(value(lens.paraxial.magnification()))
print(json.dumps(out))
