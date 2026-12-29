"""US6674582B2/example-6: microscope zoom objective, 21 elements. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 18

POSITIONS = {  # numerical aperture at the object, object distance, d19, d25, d30
    1: (0.025, 157.0375, 0.99814, 15.19042, 82.13944),
    2: (0.02, 157.0375, 28.9972, 10.29361, 59.03719),
    3: (0.015, 157.0375, 42.9967, 0.5, 54.8313),
}


def rows(d19, d25, d30):
    """Radius, thickness, index."""
    return [
        (-40.6619, 3.0298, 1.6445),  # 1
        (50.71, 6.0238, 1.834),
        (-84.3099, 0.6973, None),
        (102.8477, 3.4742, 1.8061),
        (37.5679, 7.7321, 1.48749),  # 5
        (-68.7541, d30, None),
        (-54.4101, 2.0, 1.7185),
        (27.5562, 4.7111, 1.48749),
        (-33.9989, 0.1, None),
        (29.0219, 3.2007, 1.755),  # 10
        (-1064.6111, d25, None),
        (20.2064, 3.3224, 1.80518),
        (-18.5149, 1.0014, 1.51633),
        (10.8896, 2.2337, None),
        (-11.4964, 3.2235, 1.741),  # 15
        (-6.5094, 1.0, 1.68893),
        (27.3478, d19, None),
        (INF, 1.5, None),
        (93.4836, 2.0653, 1.48749),
        (-50.4649, 0.5113, None),  # 20
        (27.9432, 3.9865, 1.497),
        (-9.2471, 1.5, 1.755),
        (-128.1662, 0.1914, None),
        (17.2294, 3.0422, 1.497),
        (-26.49, 1.5, 1.6445),  # 25
        (148.9692, 0.4885, None),
        (12.4231, 4.6385, 1.497),
        (-11.7194, 3.6946, 1.8061),
        (-19.1898, 0.1, None),
        (8.2813, 2.3508, 1.755),  # 30
        (36.1528, 0.1, None),
        (9.2642, 2.8008, 1.48749),
        (-9.3364, 1.0, 1.8061),
        (7.2882, 1.2393, None),
        (INF, 0.17, 1.521),  # 35
        (INF, 0.0, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, na, distance):
    lens = Optic("US6674582B2/example-6")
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
