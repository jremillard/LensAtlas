"""Wide-angle lens, 6 elements, 2.259 mm, f/2.2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 4
EPD = 1.02682

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16
    2: (181.98, 0.40719, -0.51865, 0.60181, -0.52709, 0.27175, -0.074236, 0.0087993),
    3: (-0.42936, 0.65614, -0.30491, -0.070741, 2.3917, -3.7155, 0.66838, 1.1076),
    5: (-16.303, 0.15329, -0.07672, -0.98661, 5.3932, -18.411, 32.53, -25.225),
    6: (-2.0692, -0.18104, -0.59907, 2.2132, -4.99, 6.0944, -3.6849, 0.58984),
    7: (-200.0, 0.01014, -1.1479, 1.9142, -1.2147, -1.0447, 1.8431, -0.62761),
    8: (-200.0, 0.18223, -0.69481, 0.7837, -0.067007, -0.72315, 0.64939, -0.16504),
    9: (-15.454, -0.33288, 0.90483, -1.5398, 1.7332, -1.2137, 0.47893, -0.082451),
    10: (-58.62, -0.14117, -0.3988, 1.0185, -1.2655, 0.92594, -0.35191, 0.052404),
    11: (3.2032, 0.25018, -0.42154, 0.40239, -0.28572, 0.1168, -0.02385, 0.0019053),
    12: (-7.3428, 0.27669, 0.011845, -0.22346, 0.16585, -0.058907, 0.010548, -0.0007538),
    13: (-4.573, -0.14157, 0.017768, -0.045427, 0.056833, -0.030897, 0.0078086, -0.00074372),
    14: (-4.1269, -0.097153, 0.015073, 0.0069643, -0.0052965, 0.0014057, -0.00017457, 8.5305e-06),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (INF, -0.836, None),  # 1
    (78.432, 0.279, 1.5444),
    (1.808, 0.557, None),
    (INF, -0.077, None),  # 4: stop
    (2.505, 0.868, 1.5444),  # 5
    (-2.139, 0.171, None),
    (-10471.576, 0.21, 1.661),
    (5.239, 0.104, None),
    (2.921, 0.477, 1.5444),
    (2.874, 0.28, None),  # 10
    (4.594, 0.615, 1.5444),
    (-1.183, 0.112, None),
    (1.538, 0.402, 1.661),
    (0.689, 0.636, None),
    (INF, 0.21, 1.5168),  # 15
    (INF, 0.456, None),  # 16
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd=EPD, angle=0.0, distance=INF):
    lens = Optic("US11808922B2/embodiment-3")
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
lens = build(ROWS, angle=58.45)
out["ih"] = chief_ray_height(lens)
print(json.dumps(out))
