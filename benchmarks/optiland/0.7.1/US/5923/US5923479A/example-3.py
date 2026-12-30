"""Wide-angle lens, 10 elements, 19.9927 mm, f/4.29. Optiland 0.7.1.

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
    22: (-1.0, -3.1088e-10, -3.8518e-13, 3.1844e-15, -6.5823e-18),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (104.6111, 3.4547, 1.6935),  # 1
    (1282.1286, 2.9558, None),
    (52.048, 1.0022, 1.744),
    (20.4865, 4.9718, None),
    (60.7226, 1.8473, 1.7),  # 5
    (20.1417, 20.8297, None),
    (118.2838, 2.2004, 1.74),
    (-63.1628, 13.3483, None),
    (INF, 2.2723, None),
    (180.4982, 0.8, 1.744),  # 10
    (19.9711, 1.5059, None),
    (22.1647, 2.0, 1.74),
    (32.5331, 2.6506, None),
    (-128.7956, 4.0067, 1.51633),
    (-21.6087, 26.3204, None),  # 15
    (-82.9637, 3.7, 1.69895),
    (49.7512, 0.3108, None),
    (50.1755, 10.5843, 1.48749),
    (-27.387, 2.1478, None),
    (52.3231, 4.7606, 1.51742),  # 20
    (-198.4388, 2.6832, None),
    (1506000.0, 0.0, 1001.0),
    (INF, 2.0, 1.694),
    (INF, 1.6247, None),
    (INF, 18.5, 1.51633),  # 25
    (INF, 1.0, None),
    (INF, 50.5, 1.6968),
    (INF, 1.5001, None),  # 28
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF, front=1.0, first=1):
    """first: number of the first row in the lens."""
    lens = Optic("US5923479A/example-3")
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
out["fg2"] = focal_length(build(ROWS[9:28], first=10))
print(json.dumps(out))
