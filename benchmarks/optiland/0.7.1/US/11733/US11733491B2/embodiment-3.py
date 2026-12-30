"""Wide-angle lens, 6 elements, 2.611 mm, f/2.4. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 4
EPD = 1.08792

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    2: (-28.771, -0.012176, 0.4077, -5.5724, 48.006, -256.89, 866.18, -1782.0, 2049.1, -1007.6),
    3: (8.3646, 0.011629, -0.58036, 13.675, -167.91, 1292.7, -6213.1, 18288.0, -30122.0, 21474.0),
    5: (-99.0, -0.15139, -0.33579, 2.6983, -16.534, -13.352, 745.71, -3995.2, 9162.5, -7797.4),
    6: (0.19937, 0.24999, -4.3194, 28.71, -146.04, 535.95, -1370.5, 2325.5, -2371.2, 1120.7),
    7: (-98.983, 0.22093, -3.6324, 21.37, -91.463, 271.1, -533.5, 660.31, -464.17, 141.98),
    8: (-63.606, 0.39814, -2.3379, 9.2025, -27.818, 59.705, -86.533, 79.882, -42.064, 9.5456),
    9: (3.8094, -0.3063, 0.85633, -3.9154, 11.924, -22.654, 25.642, -15.553, 4.008, -0.12302),
    10: (-99.0, -0.33812, 1.2134, -4.3005, 9.9938, -15.762, 16.483, -11.0, 4.2372, -0.71058),
    11: (-0.77929, -0.43583, 1.5465, -2.7224, 2.0439, 0.86377, -3.1157, 2.6514, -1.0374, 0.16068),
    12: (-3.3121, -0.41326, 0.74781, -1.1958, 1.5808, -1.8951, 1.8015, -1.0684, 0.33547, -0.042415),
    13: (0.17791, 0.061176, -0.16316, -0.013653, 0.15016, -0.13152, 0.05755, -0.014198, 0.0018823, -0.00010446),
    14: (-4.9686, 0.098714, -0.20876, 0.16436, -0.076168, 0.022286, -0.0041603, 0.00048009, -3.1194e-05, 8.729e-07),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (INF, -0.276, None),  # 1
    (5.894, 0.216, 1.6701),
    (16.869, 0.06, None),
    (INF, 0.043, None),  # 4: stop
    (-16.624, 0.382, 1.5661),  # 5
    (-1.534, 0.038, None),
    (-9385.112, 0.2, 1.6701),
    (2.426, 0.195, None),
    (9.15, 0.458, 1.5444),
    (9.083, 0.393, None),  # 10
    (-2.476, 0.63, 1.5346),
    (-0.655, 0.03, None),
    (2.235, 0.474, 1.6701),
    (0.757, 0.7, None),
    (INF, 0.21, 1.5168),  # 15
    (INF, 0.503, None),  # 16
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd=EPD, angle=0.0, distance=INF):
    lens = Optic("US11733491B2/embodiment-3")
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
lens = build(ROWS, angle=50.2)
out["ih"] = chief_ray_height(lens)
print(json.dumps(out))
