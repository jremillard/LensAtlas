"""Camera lens, 3 elements, 5 mm, f/2.8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 1
EPD = 0.25  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16
    4: (0.0, 0.090752938, -0.075719461, 0.15407556, -0.0089984897, 0.10958098, -0.11614418, -0.088493986),
    5: (0.0, 0.058081303, -0.018125923, 0.020405245, 0.0075292315, -0.0026990959, -0.003983865, 0.0018216606),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (1.476838, 1.0756, 1.497),  # 1
    (4.122071, 0.171, None),
    (INF, 0.8626, None),
    (-0.9384097, 0.6563, 1.59),
    (-1.458057, 0.0989, None),  # 5
    (4.379582, 1.3959, 1.53),
    (22.64364, 1.3088, None),
    (INF, 0.406, 1.517),
    (INF, 0.025, None),  # 9
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7061695B2/example-2")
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
            is_stop=i == min(STOP, len(table)),
            **extra,
        )
    lens.surfaces.add(index=len(table) + 1)
    lens.set_aperture("EPD", EPD)
    lens.fields.set_type("angle")
    lens.fields.add(y=0)
    lens.wavelengths.add(WAVELENGTH, is_primary=True)
    return lens


def focus(lens):
    """Paraxial, from the last row of the table."""
    y, u = lens.paraxial.marginal_ray()
    return -value(y[-2]) / value(u[-2])


out = {}
lens = build(ROWS)
out["bf"] = focus(lens)
print(json.dumps(out))
