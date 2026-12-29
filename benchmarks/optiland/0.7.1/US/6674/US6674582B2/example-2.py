"""US6674582B2/example-2: microscope zoom objective, 23 elements. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 20

POSITIONS = {  # numerical aperture at the object, object distance, d20, d27, d33
    1: (0.025, 157.0375, 3.69938, 8.4951, 75.63512),
    2: (0.02, 157.0375, 8.15942, 4.8404, 74.82978),
    3: (0.0183333, 157.0375, 9.64603, 1.1858, 76.99777),
}


def rows(d20, d27, d33):
    """Radius, thickness, index."""
    return [
        (-40.6619, 3.0298, 1.6445),  # 1
        (50.71, 6.0238, 1.834),
        (-84.3099, 0.6973, None),
        (102.8477, 3.4742, 1.8061),
        (37.5679, 7.7321, 1.48749),  # 5
        (-68.7541, d33, None),
        (30.4422, 4.63, 1.497),
        (-31.9759, 2.4973, 1.7185),
        (-93.0066, 0.1, None),
        (21.6991, 4.1948, 1.497),  # 10
        (-41.8065, 2.0, 1.762),
        (-109.4189, d27, None),
        (-41.1135, 2.0, 1.80518),
        (-9.9751, 1.0, 1.51823),
        (7.5666, 1.5433, None),  # 15
        (-7.4509, 3.6611, 1.78472),
        (-8.7892, 1.3688, 1.741),
        (17.643, 2.4556, 1.76182),
        (174.9921, d20, None),
        (INF, 0.7027, None),  # 20
        (-156.282, 2.4089, 1.755),
        (-21.9, 3.1111, None),
        (39.0207, 4.4291, 1.43875),
        (-10.6152, 1.5, 1.834),
        (-78.429, 0.1, None),  # 25
        (22.6293, 2.6142, 1.755),
        (-403.3639, 0.1886, None),
        (45.9781, 2.6003, 1.497),
        (-37.5871, 0.2288, None),
        (17.3463, 5.6036, 1.43875),  # 30
        (-15.1444, 1.5119, 1.755),
        (117.4806, 0.3039, None),
        (11.9302, 2.9333, 1.497),
        (-40.7184, 0.1438, None),
        (10.6379, 4.1924, 1.48749),  # 35
        (-8.8314, 2.7211, 1.834),
        (29.0283, 1.2558, None),
        (INF, 0.17, 1.521),
        (INF, 0.0, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, na, distance):
    lens = Optic("US6674582B2/example-2")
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
