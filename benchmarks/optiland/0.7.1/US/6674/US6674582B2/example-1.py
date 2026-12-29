"""US6674582B2/example-1: microscope zoom objective, 20 elements. Optiland 0.7.1.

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
    1: (0.025, 157.0375, 1.50356, 12.6587, 84.32435),
    2: (0.02, 157.0375, 20.3202, 8.6095, 69.55691),
    3: (0.015, 157.0375, 29.72845, 0.5111, 68.24706),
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
        (29.2453, 3.7906, 1.48749),
        (-27.3412, 2.5, 1.7185),
        (-200.2317, 0.1, None),
        (44.9254, 2.4841, 1.48749),  # 10
        (-90.7258, d24, None),
        (84.0355, 2.1115, 1.80518),
        (-14.2484, 1.0203, 1.51823),
        (16.7672, 1.4452, None),
        (-13.0278, 1.5, 1.7552),  # 15
        (-24.5965, 2.2472, 1.741),
        (32.4034, d18, None),
        (INF, 3.3779, None),
        (136.7298, 2.0367, 1.51823),
        (-50.6501, 0.1, None),  # 20
        (37.5765, 3.9815, 1.43875),
        (-9.1121, 3.3424, 1.804),
        (-51.9492, 0.1, None),
        (21.4783, 2.5665, 1.497),
        (-101.2916, 0.15, None),  # 25
        (14.6612, 5.7435, 1.497),
        (-13.3863, 2.2857, 1.788),
        (-46.2811, 0.1, None),
        (12.5242, 2.9416, 1.56907),
        (-42.787, 0.1, None),  # 30
        (8.7211, 4.789, 1.651),
        (-5.9444, 1.2783, 1.834),
        (6.7337, 1.2514, None),
        (INF, 0.17, 1.521),
        (INF, 0.0, None),  # 35
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, na, distance):
    lens = Optic("US6674582B2/example-1")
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
