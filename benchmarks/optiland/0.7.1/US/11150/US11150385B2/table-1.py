"""Telephoto lens, 13 elements, 102.128 mm, f/1.45. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 15
EPD = 1.0  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    22: (0.0, 9.931e-07, -1.978e-09, 8.134e-12, -1.116e-14),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (176.4117, 7.081, 1.59349),  # 1
    (-997.0519, 0.1, None),
    (96.8569, 9.766, 1.49782),
    (-2499.531, 0.1, None),
    (64.1629, 13.758, 1.49782),  # 5
    (-222.0685, 3.5, 1.738),
    (171.0468, 8.522, None),
    (-136.0808, 4.0, 1.80809),
    (-85.916, 2.5, 1.48749),
    (40.4136, 15.664, None),  # 10
    (121.4343, 5.687, 1.72916),
    (-106.5598, 0.1, None),
    (97.9638, 1.8, 1.61505),
    (33.6133, 6.326, None),
    (INF, 6.526, None),  # 15
    (-52.4088, 1.6, 1.59238),
    (71.1486, 3.733, 1.72916),
    (478.6138, 0.1, None),
    (80.791, 8.33, 1.75596),
    (-33.8392, 1.6, 1.58128),  # 20
    (61.4158, 4.724, 1.89799),
    (-225.3584, 41.300837, None),  # 22
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US11150385B2/table-1")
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


def focal_length(lens):
    return value(lens.paraxial.f2())


def focus(lens):
    """Paraxial, from the last row of the table."""
    y, u = lens.paraxial.marginal_ray()
    return -value(y[-2]) / value(u[-2])


out = {}
lens = build(ROWS)
out["f"] = focal_length(lens)
out["bf"] = focus(lens)
print(json.dumps(out))
