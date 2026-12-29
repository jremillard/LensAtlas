"""US6674582B2/example-4: microscope zoom objective, 21 elements. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 18

POSITIONS = {  # numerical aperture at the object, object distance, d20, d26, d31
    1: (0.025, 157.0375, 0.596, 48.8858, 51.9947),
    2: (0.02, 157.0375, 22.1568, 24.7095, 54.6102),
    3: (0.0183333, 157.0375, 29.3437, 0.5332, 71.5996),
}


def rows(d20, d26, d31):
    """Radius, thickness, index."""
    return [
        (-40.6619, 3.0298, 1.6445),  # 1
        (50.71, 6.0238, 1.834),
        (-84.3099, 0.6973, None),
        (102.8477, 3.4742, 1.8061),
        (37.5679, 7.7321, 1.48749),  # 5
        (-68.7541, d31, None),
        (107.3929, 3.2803, 1.497),
        (-51.5972, 2.6671, 1.8061),
        (-306.9444, 0.1, None),
        (2533.9503, 2.0, 1.48749),  # 10
        (-74.2462, d26, None),
        (11.1597, 3.973, 1.80518),
        (33.8899, 1.3844, 1.52249),
        (7.1914, 1.882, None),
        (-30.3865, 1.6234, 1.755),  # 15
        (-10.7939, 1.0, 1.80518),
        (37.9426, d20, None),
        (INF, 1.6504, None),
        (-8.0383, 2.2473, 1.51742),
        (-20.4652, 0.1, None),  # 20
        (34.9543, 3.7492, 1.43875),
        (-10.0499, 1.5, 1.8061),
        (-13.5075, 0.1, None),
        (58.2051, 1.6718, 1.497),
        (-66.4302, 0.1, None),  # 25
        (28.9782, 1.6676, 1.497),
        (420.0332, 0.1, None),
        (13.1386, 4.6417, 1.43875),
        (-13.8246, 1.5, 1.755),
        (25.0084, 0.454, None),  # 30
        (10.848, 3.0596, 1.56907),
        (-31.3516, 0.1, None),
        (6.4314, 3.8833, 1.48749),
        (-35.9059, 3.0098, 1.7859),
        (8.3465, 0.9086, None),  # 35
        (INF, 0.17, 1.521),
        (INF, 0.0, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, na, distance):
    lens = Optic("US6674582B2/example-4")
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
