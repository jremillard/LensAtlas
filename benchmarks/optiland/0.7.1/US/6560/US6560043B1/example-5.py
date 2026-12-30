"""Camera module lens, 3 elements, 4.613 mm, f/2.8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 4
EPD = 0.23  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8
    2: (1.260039, 0.05567776, -0.004946849, 0.0002815582),
    3: (-6.682073, 0.0463025, 0.0, 0.0),
    5: (-4.523719, 0.0, 0.0, 0.0),
    6: (-3.153085, 0.0, 0.0, 0.0),
    7: (-6.580016, -0.02089169, 0.01778772, -0.003035464),
    8: (-0.429804, 0.000749139, -0.0009743472, 0.001367406),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (INF, 0.25, None),  # 1
    (-3.035, 1.58, 1.52),
    (-2.407, 0.05, None),
    (INF, 0.64, None),
    (3.063, 0.81, 1.59),  # 5
    (0.974, 0.24, None),
    (1.963, 1.53, 1.52),
    (-2.378, 4.8391, None),  # 8
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF, front=1.0, first=1):
    """first: number of the first row in the lens."""
    lens = Optic("US6560043B1/example-5")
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


def focus(lens):
    """Paraxial, from the last row of the table."""
    y, u = lens.paraxial.marginal_ray()
    return -value(y[-2]) / value(u[-2])


out = {}
lens = build(ROWS)
out["f"] = focal_length(lens)
out["bf"] = focus(lens)
out["f_element1"] = focal_length(build(ROWS[1:3], first=2))
out["f_element2"] = focal_length(build(ROWS[4:6], first=5))
out["f_element3"] = focal_length(build(ROWS[6:8], first=7))
print(json.dumps(out))
