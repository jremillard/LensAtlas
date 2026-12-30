"""Camera lens, 4 elements, 4.45 mm, f/2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 5
EPD = 0.22  # no value depends on it

ASPHERES = {  # surface: K, A3, A4, A5, A6, A7, A8, A9, A10
    3: (-1.3164242, -0.0004679225, -0.001280599, 0.001990055, -5.223815e-05, -0.00127112, 0.0008592271, -0.0002319489, 2.288504e-05),
    4: (-8.466791, -0.001828666, 0.00162862, -0.0003032541, -0.0003955487, -0.0004199751, 0.0006414328, -0.0002629731, 3.584034e-05),
    6: (-7.7816612, 0.007139665, 0.005135507, -0.002692152, -0.004433301, 0.001067722, 0.001433973, -0.0007827731, 0.0001186066),
    7: (-20.26323, 0.01545839, 0.002526383, -0.01210204, -0.002538679, 0.002891343, -0.0001898149, 1.957206e-05, -4.410515e-05),
    8: (-7.8454445, 0.01247167, -0.007594276, 0.000104683, 0.0002088273, -0.0004077777, -0.0002372916, 0.0003917818, -9.503213e-05),
    9: (11.141941, 0.00189856, 0.005960888, 0.001496557, 0.0007986443, -0.0007652755, 5.512776e-05, 0.0001200995, -1.834529e-05),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (-15.1912, 0.9, 1.58913),  # 1
    (6.6386, 6.078, None),
    (6.5919, 2.998, 1.69098),
    (-4.7202, 0.331, None),
    (INF, 1.074, None),  # 5
    (-1.9901, 0.701, 1.614),
    (10.5287, 0.203, None),
    (2.2688, 2.0, 1.53391),
    (-8.8239, 4.201, None),
    (INF, 0.5, 1.5168),  # 10
    (INF, 0.5, None),  # 11
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF, first=1):
    """first: number of the first row in the lens."""
    lens = Optic("US8508862B2/example-2")
    lens.surfaces.add(index=0, thickness=distance)
    for i, (radius, thickness, index) in enumerate(table, start=1):
        extra = {}
        if first + i - 1 in ASPHERES:
            conic, *terms = ASPHERES[first + i - 1]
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
radius, thickness, index = ROWS[0]
out["f_1"] = focal_length(build([(radius, thickness, index), (ROWS[1][0], 0.0, None)], first=1))
print(json.dumps(out))
