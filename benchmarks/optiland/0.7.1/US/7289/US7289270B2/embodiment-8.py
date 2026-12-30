"""Wide-angle projection lens with room for a mirror, 82.6 degrees. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 8
EPD = 0.05  # no value depends on it

ASPHERES = {  # surface: K, A3, A4, A5, A6, A7, A8, A9, A10, A11, A12, A13, A14, A15
    1: (-1.074, 0.03439, 0.0084644, -0.0013923, -0.0030186, 0.00045837, 0.00038366, -8.3457e-06, -3.5247e-05, -3.3e-06, 2.657e-06, -5.1782e-08, -1.8413e-09, -3.153e-09),
    2: (-0.4224, 0.047686, 0.0063149, -0.0018709, -0.0020364, -4.5283e-05, 0.00017039, 2.0729e-05, 1.556e-05, 6.2209e-06, -9.5622e-06, -1.3157e-08, -1.7128e-08, 2.7996e-08),
    10: (0.0, 0.0, 0.088685, -0.20505, 0.34835, -0.27262, 0.02452, 0.025554, -0.0057864, 0.003695, 0.0033163, 0.0, 0.0, 0.0),
    11: (0.0, 0.0, 0.092105, 0.055769, -0.29197, 0.42901, -0.16764, -0.14366, -0.0069608, 0.082864, 0.0013655, 0.0, 0.0, 0.0),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (19.7739, 0.6104, 1.491),  # 1
    (3.3759, 1.7201, None),
    (-13.8388, 0.1554, 1.62041),
    (1.8475, 4.1127, None),
    (6.5722, 0.5732, 1.7432),  # 5
    (-8.2096, 1.8311, None),
    (INF, 0.948, None),
    (INF, 0.4217, None),
    (INF, 0.6765, None),
    (1.4413, 0.2775, 1.491),  # 10
    (1.5308, 0.5234, None),
    (39.6744, 0.0999, 1.8061),
    (1.4611, 0.7807, 1.58913),
    (-10.738, 0.0555, None),
    (3.4209, 1.0082, 1.51633),  # 15
    (-2.4087, 0.8124, None),
    (INF, 2.3194, 1.51633),
    (INF, 0.0, None),  # 18
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7289270B2/embodiment-8")
    lens.surfaces.add(index=0, thickness=distance)
    for i, (radius, thickness, index) in enumerate(table, start=1):
        extra = {}
        if i in ASPHERES:
            conic, *terms = ASPHERES[i]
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


def focus(lens):
    """Paraxial, from the last row of the table."""
    y, u = lens.paraxial.marginal_ray()
    return -value(y[-2]) / value(u[-2])


out = {}
lens = build(ROWS)
out["f"] = focal_length(lens)
out["image"] = focus(lens)
print(json.dumps(out))
