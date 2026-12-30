"""Projection television lens with field lens, 13.5 mm F/2.4, embodiment 6. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 22
EPD = 0.68  # no value depends on it
DISTANCE = 1118.0  # of the object

ASPHERES = {  # surface: K, A4, A6
    22: (0.4309292, 9.8301052e-07, 4.6928997e-09),
    23: (-10.32267, 3.6551641e-06, 7.8845528e-09),
    24: (-0.6293088, -3.6114262e-06, -4.5696289e-08),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (74.43409, 1.34933, 1.63636),  # 1
    (52.3854, 5.879421, None),
    (64.9835, 1.209907, 1.805181),
    (43.11348, 13.17439, None),
    (93.36637, 13.91581, 1.761819),  # 5
    (-317.3023, 3.345759, None),
    (90.22381, 6.698748, 1.63854),
    (25.39155, 15.31231, None),
    (-65.78767, 1.199981, 1.559819),
    (43.01645, 14.0852, None),  # 10
    (140.4263, 15.31696, 1.60311),
    (-37.52746, 0.1999987, None),
    (1796.544, 1.200002, 1.651597),
    (29.90319, 23.2087, None),
    (52.57905, 13.6898, 1.7552),  # 15
    (-473.4674, 4.790808, None),
    (-54.29796, 24.62168, 1.531717),
    (-48.65431, 12.36468, None),
    (-59.41306, 6.270782, 1.761798),
    (37.80685, 5.012923, 1.5924),  # 20
    (-78.71179, 3.144209, None),
    (44.76271, 16.53947, 1.65844),
    (-108.3318, 49.25056, None),
    (30.0, 6.0, 1.5168),
    (INF, 1.1, None),  # 25
    (INF, 2.74, 1.471693),
    (INF, 1.589223, None),  # 27
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF, front=1.0, first=1):
    """first: number of the first row in the lens."""
    lens = Optic("US6577455B2/embodiment-6")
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


def magnification(lens):
    return value(lens.paraxial.magnification())


out = {}
lens = build(ROWS)
out["f"] = focal_length(lens)
lens = build(ROWS, distance=DISTANCE)
out["magnification"] = magnification(lens)
out["f_front"] = focal_length(build(ROWS[0:23], first=1))
print(json.dumps(out))
