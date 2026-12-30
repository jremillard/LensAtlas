"""Camera lens, 6 elements, 4.64 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 5
EPD = 0.23  # no value depends on it

ASPHERES = {  # surface: K, A3, A4, A5, A6
    8: (0.0, -0.00012696502, 0.00057692717, 8.5967711e-07, -0.0002963118),
    9: (0.0, 0.00075253811, -0.0015523057, 0.00045510611, -0.00023896013),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (7.6714, 1.60001, 1.9037),  # 1
    (2.9037, 1.49997, None),
    (22.7597, 2.39996, 1.9037),
    (-8.4694, 0.5, None),
    (INF, 1.25, None),  # 5
    (22.152, 0.98387, 1.9229),
    (6.2, 0.51, None),
    (INF, 2.39997, 1.8061),
    (-5.1371, 0.10724, None),
    (6.6027, 3.1, 1.618),  # 10
    (-6.6027, 0.8, None),
    (-5.2467, 0.7, 1.9229),
    (INF, 0.5, None),
    (INF, 0.4, 1.5168),
    (INF, 1.97002, None),  # 15
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF, first=1):
    """first: number of the first row in the lens."""
    lens = Optic("US9632288B2/example-3")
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
radius, thickness, index = ROWS[5]
out["f_element3"] = focal_length(build([(radius, thickness, index), (ROWS[6][0], 0.0, None)], first=6))
print(json.dumps(out))
