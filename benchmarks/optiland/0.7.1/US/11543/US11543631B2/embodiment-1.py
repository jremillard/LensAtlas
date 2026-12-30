"""Wide-angle lens, 5 elements, 1.955 mm, f/2.04. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 4
EPD = 0.958333

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    2: (-21.081, 0.38077, -0.28273, 0.16418, 5.6056, -32.425, 91.716, -146.04, 125.6, -45.831),
    3: (-77.837, 1.3421, -3.8014, 3.5506, 171.63, -1632.1, 7796.9, -21647.0, 33447.0, -22639.0),
    5: (85.153, 0.0095353, -0.9421, 26.541, -503.72, 5304.0, -34173.0, 133990.0, -296430.0, 284750.0),
    6: (0.15546, -0.67573, 2.0032, 8.744, -172.87, 1035.5, -3547.0, 7410.5, -8788.5, 4506.3),
    7: (99.0, -1.1826, 6.2834, -46.24, 294.14, -1331.2, 3792.6, -6383.4, 5797.1, -2188.6),
    8: (11.858, -0.6977, 2.7558, -14.532, 62.096, -187.68, 359.95, -413.41, 260.63, -69.65),
    9: (6.273, 0.16245, -0.33978, 1.0313, -2.572, 9.9658, -30.734, 47.841, -34.725, 9.5049),
    10: (-1.2415, -0.062169, 1.7238, -8.7316, 24.265, -42.728, 48.812, -34.938, 14.164, -2.4626),
    11: (-19.938, 0.11602, -0.8241, 1.5866, -1.9346, 1.5442, -0.78064, 0.22314, -0.027624, 0.00028427),
    12: (-3.801, -0.19758, 0.13056, -0.060779, 0.0092404, 0.0093109, -0.0078457, 0.0027673, -0.00048378, 3.4128e-05),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (INF, -0.568, None),  # 1
    (2.821, 0.329, 1.6359),
    (2.21, 0.239, None),
    (INF, 0.009, None),  # 4: stop
    (16.331, 0.608, 1.545),  # 5
    (-1.392, 0.072, None),
    (-100.0, 0.23, 1.661),
    (3.472, 0.214, None),
    (-2.857, 0.94, 1.545),
    (-0.705, 0.049, None),  # 10
    (1.177, 0.429, 1.6153),
    (0.542, 0.5, None),
    (INF, 0.21, 1.5168),
    (INF, 0.411, None),  # 14
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd=EPD, angle=0.0, distance=INF):
    lens = Optic("US11543631B2/embodiment-1")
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
lens = build(ROWS, angle=48.9)
out["ih"] = chief_ray_height(lens)
print(json.dumps(out))
