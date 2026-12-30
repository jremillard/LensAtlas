"""Wide-angle lens, 11 elements, 20.08897 mm, f/4.29. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 9
EPD = 1.0  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    23: (-1.0, -3.3017e-10, 8.2694e-14, 7.9035e-16, -1.2068e-18),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (99.4872, 3.5215, 1.7859),  # 1
    (8668.3486, 0.4329, None),
    (57.607, 0.9722, 1.48749),
    (17.5453, 6.6586, None),
    (-83.0836, 1.0, 1.717),  # 5
    (29.2751, 9.4332, None),
    (-709.652, 2.9624, 1.717),
    (-40.9467, 26.0911, None),
    (INF, 2.1833, None),
    (441.2731, 1.1848, 1.72),  # 10
    (23.5649, 2.7936, None),
    (32.4575, 4.7936, 1.72825),
    (219.486, 2.7003, None),
    (-136.4942, 3.0558, 1.51633),
    (-24.8593, 20.4303, None),  # 15
    (132.5575, 9.9762, 1.48749),
    (-22.1073, 1.3989, 1.762),
    (51.8573, 0.4088, None),
    (53.4849, 12.2885, 1.48749),
    (-27.4506, 1.4997, None),  # 20
    (71.3748, 4.688, 1.51823),
    (-140.8943, 1.4915, None),
    (1902000.0, 0.0, 1001.0),
    (INF, 2.0, 1.694),
    (INF, 1.5, None),  # 25
    (INF, 18.5, 1.51633),
    (INF, 1.0, None),
    (INF, 50.5, 1.6968),
    (INF, 1.4998, None),  # 29
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF, front=1.0, first=1):
    """first: number of the first row in the lens."""
    lens = Optic("US5923479A/example-5")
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
out["fg1"] = focal_length(build(ROWS[0:8], first=1))
out["fg2"] = focal_length(build(ROWS[9:29], first=10))
print(json.dumps(out))
