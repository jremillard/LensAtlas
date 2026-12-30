"""Phone camera lens, 2 elements, 3.4 mm, f/2.8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.546074  # um
STOP = 1
EPD = 0.17  # no value depends on it

ASPHERES = {  # surface: K, A4, A6
    2: (0.0, -0.06755532, -0.04773123),
    3: (-2.713984, -0.08656371, -0.002012928),
    4: (0.0, -0.05820067, 0.01221951),
    5: (-3.817369, 0.006869367, 0.003343374),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (INF, 0.05, None),  # 1
    (-25.266, 2.0, 1.49405),
    (-0.899, 0.05, None),
    (3.105, 0.7, 1.58961),
    (0.905, 0.6, None),  # 5
    (INF, 0.3, 1.51825),
    (INF, 1.499, None),  # 7
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF, front=1.0, first=1):
    """first: number of the first row in the lens."""
    lens = Optic("US6836376B2/example-2")
    lens.surfaces.add(index=0, thickness=distance, material=IdealMaterial(front))
    for i, (radius, thickness, index) in enumerate(table, start=1):
        extra = {}
        if first + i - 1 in ASPHERES:
            conic, *terms = ASPHERES[first + i - 1]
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
    """1 / power, so that it does not depend on the last medium and direction."""
    y, u = lens.paraxial.marginal_ray()
    index = value(lens.surfaces.n(WAVELENGTH)[-2])
    return -value(y[1]) / (value(u[-2]) * index)


out = {}
lens = build(ROWS)
out["f"] = focal_length(lens)
out["f_element1"] = focal_length(build(ROWS[1:3], first=2))
out["f_element2"] = focal_length(build(ROWS[3:5], first=4))
print(json.dumps(out))
