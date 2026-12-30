"""Aerial reconnaissance camera lens 1.8 m f/6 with mirrors, visible path. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 1
EPD = 1.0  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    2: (-0.79349, 2.329112e-11, -2.801288e-18, 1.310912e-23, -2.527523e-29),
    3: (-5.741358, 0.0, 0.0, 0.0, 0.0),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (INF, 76.2, None),  # 1
    (-1313.069256, -405.1173, "mirror"),
    (-748.733326, 495.33048, "mirror"),
    (INF, 76.2, None),
    (197.1167, 12.7, 1.8052),  # 5
    (230.28402, 27.56154, None),
    (-504.99264, 12.98702, 1.54814),
    (-232.73258, 36.53282, None),
    (-189.1665, 12.7, 1.7552),
    (959.93458, 0.254, None),  # 10
    (96.71558, 12.7, 1.54814),
    (92.90304, 23.23592, None),
    (165.01364, 41.91, 1.68273),
    (263.87298, 19.55546, None),
    (INF, 1.27, 1.5168),  # 15
    (INF, 1.27, None),  # 16
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5841574A/table-1")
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
            material="mirror" if index == "mirror" else IdealMaterial(index) if index else "air",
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
print(json.dumps(out))
