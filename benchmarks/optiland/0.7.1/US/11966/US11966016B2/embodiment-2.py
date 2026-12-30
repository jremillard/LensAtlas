"""Wide-angle lens, 6 elements, 1.722 mm, f/2.4. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 4
EPD = 0.7175

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16
    2: (34.15, 0.63122, -0.81873, 1.2345, -1.5169, 1.403, -0.9202, 0.28243),
    3: (-4.6591, 0.88241, -0.8014, 2.8162, -10.153, 33.252, -55.649, 31.903),
    5: (-10.076, 0.037202, 0.37248, -13.811, 136.8, -824.43, 2561.4, -3312.7),
    6: (-11.188, -1.4205, 5.0214, -17.872, 36.888, -46.818, 32.895, -18.035),
    7: (20.502, -0.73125, 0.36169, -0.11123, -3.7161, -2.0422, 25.0, -23.168),
    8: (-13.818, 0.11795, -1.8411, 7.7172, -19.692, 29.36, -23.942, 8.6414),
    9: (6.4926, 0.44151, -0.76278, 0.53441, 3.7375, -10.439, 10.64, -3.9838),
    10: (-3.0933, 0.72653, -4.3339, 10.636, -16.23, 15.743, -8.3752, 1.7884),
    11: (89.656, 1.2574, -4.4106, 8.4106, -11.739, 10.903, -5.8067, 1.3071),
    12: (-2.529, 1.4979, -3.6763, 4.7635, -3.8726, 2.0301, -0.66332, 0.10362),
    13: (-1.4628, -0.23656, -1.9985, 4.3379, -4.2589, 2.1616, -0.51649, 0.040372),
    14: (-3.127, -0.54761, 0.60126, -0.41248, 0.179, -0.048055, 0.0071622, -0.00044393),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (INF, -0.839, None),  # 1
    (-6.432, 0.246, 1.5444),
    (4.475, 0.593, None),
    (INF, 0.0, None),  # 4: stop
    (2.627, 0.664, 1.5444),  # 5
    (-1.078, 0.02, None),
    (3.425, 0.21, 1.64),
    (1.7, 0.223, None),
    (-2.803, 0.553, 1.5444),
    (-1.866, 0.108, None),  # 10
    (-45.641, 0.392, 1.5444),
    (-1.067, 0.096, None),
    (1.984, 0.316, 1.64),
    (0.588, 0.321, None),
    (INF, 0.21, 1.5168),  # 15
    (INF, 0.214, None),  # 16
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd=EPD, angle=0.0, distance=INF):
    lens = Optic("US11966016B2/embodiment-2")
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
lens = build(ROWS, angle=60.0)
out["ih"] = chief_ray_height(lens)
print(json.dumps(out))
