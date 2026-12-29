"""US6674582B2/example-9: microscope zoom objective, 20 elements. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 18

POSITIONS = {  # numerical aperture at the object, object distance, d17, d23, d28
    1: (0.025, 157.0436, 0.99158, 29.48771, 7.26951),
    2: (0.02, 157.0436, 3.64313, 19.82495, 14.28073),
    3: (0.0175, 157.0436, 4.96891, 0.49977, 32.28012),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    22: (-0.8448, -3.0742e-05, -1.4891e-09, 0.0, 0.0),
    25: (0.0, -7.5356e-07, -1.9643e-08, 0.0, 0.0),
    28: (0.0, -6.7137e-06, 1.2296e-07, 0.0, 0.0),
}  # fmt: skip


def rows(d17, d23, d28):
    """Radius, thickness, index."""
    return [
        (-40.6619, 3.0298, 1.6445),  # 1
        (50.71, 6.0238, 1.834),
        (-84.3099, 0.6973, None),
        (102.848, 3.4742, 1.8061),
        (37.5679, 7.7321, 1.48749),  # 5
        (-68.7541, d28, None),
        (79.3145, 4.585, 1.497),
        (-54.4167, 2.0, 1.76182),
        (-132.2199, 0.1, None),
        (42.3948, 3.644, 1.56907),  # 10
        (531.983, d23, None),
        (-90.7682, 1.9, 1.74),
        (-10.8034, 1.0, 1.755),
        (11.1509, 1.2366, None),
        (-10.0314, 1.0, 1.67003),  # 15
        (9.8807, 5.0, 1.80518),
        (343.869, d17, None),
        (INF, 1.5, None),
        (27.3134, 7.834, 1.43875),
        (-8.6521, 1.8, 1.804),  # 20
        (-16.7009, 0.1, None),
        (13.1119, 6.716, 1.43875),
        (-37.0658, 1.5, 1.834),
        (95.4689, 3.828, 1.43875),
        (-35.9588, 0.1, None),  # 25
        (22.1172, 3.414, 1.43875),
        (-583.6711, 0.1, None),
        (15.3749, 3.833, 1.56907),
        (INF, 0.1, None),
        (9.9879, 6.616, 1.58913),  # 30
        (-9.0446, 3.077, 1.834),
        (9.4339, 1.0976, None),
        (INF, 0.17, 1.521),
        (INF, 0.0, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, na, distance):
    lens = Optic("US6674582B2/example-9")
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
            material=IdealMaterial(index) if index else "air",
            is_stop=i == STOP,
            **extra,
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
