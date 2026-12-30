"""Wide-angle lens, 4 elements, 1.232 mm, f/2.01. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 4
EPD = 0.612935

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    2: (-65.466, 1.7217, -7.1013, 57.505, -511.35, 3315.1, -14003.0, 36422.0, -52972.0, 32975.0),
    3: (4.9711, 3.7563, -33.654, 1313.2, -30853.0, 453480.0, -4160900.0, 23230000.0, -71853000.0, 94096000.0),
    5: (32.019, 0.43098, 3.4667, -297.44, 7493.2, -100790.0, 812280.0, -4108800.0, 12719000.0, -18991000.0),
    6: (-188.23, -5.0785, 33.772, -229.63, 1237.7, -4731.4, 12115.0, -19734.0, 18546.0, -7686.3),
    7: (-8.8354, 0.010156, -2.0269, 14.194, -64.267, 217.13, -496.19, 663.69, -441.34, 100.5),
    8: (-0.6683, 2.3586, -20.524, 113.31, -426.41, 1166.9, -2271.1, 2888.8, -2105.2, 662.7),
    9: (-199.0, 0.36545, -26.116, 214.33, -988.95, 2995.0, -6065.8, 7846.4, -5811.1, 1865.7),
    10: (-0.82584, -3.893, 15.607, -48.51, 113.52, -198.27, 245.54, -200.07, 95.104, -19.848),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (INF, -0.454, None),  # 1
    (-2.547, 0.214, 1.6153),
    (2.242, 0.24, None),
    (INF, -0.014, None),  # 4: stop
    (4.496, 0.876, 1.5346),  # 5
    (123.556, 0.049, None),
    (0.621, 0.591, 1.5346),
    (-0.955, 0.04, None),
    (2.145, 0.258, 1.67),
    (0.554, 0.33, None),  # 10
    (INF, 0.61, 1.5168),
    (INF, 0.227, None),  # 12
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd=EPD, angle=0.0, distance=INF):
    lens = Optic("US11467373B2/embodiment-1")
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
    lens.set_aperture("EPD", epd)
    lens.fields.set_type("angle")
    lens.fields.add(y=0)
    lens.fields.add(y=angle)
    lens.wavelengths.add(WAVELENGTH, is_primary=True)
    return lens


def focal_length(lens):
    return value(lens.paraxial.f2())


def chief_ray_height(lens):
    lens.ray_tracer.set_aiming("robust")
    try:
        return abs(value(lens.trace_generic(0, 1, 0, 0, WAVELENGTH).y))
    except ValueError:  # no chief ray found
        return np.nan


out = {}
lens = build(ROWS)
out["f"] = focal_length(lens)
lens = build(ROWS, angle=51.5)
out["ih"] = chief_ray_height(lens)
print(json.dumps(out))
