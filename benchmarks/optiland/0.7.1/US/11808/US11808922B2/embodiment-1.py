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
    2: (200.0, 0.3768, -0.30039, 0.22241, -0.060946, -0.005271, -0.039727, 0.022156),
    3: (-13.421, 0.57786, -0.39265, 1.0391, -3.3352, 8.3763, -10.735, 4.8368),
    5: (-157.75, 0.13386, -0.70366, 2.1227, -6.9864, 11.628, -9.4842, -0.96038),
    6: (-1.345, -0.13026, -0.46383, 0.71423, -1.1775, 0.32394, 1.2782, -1.2069),
    7: (200.0, 0.023187, -0.70043, 0.41054, 1.9266, -6.6262, 8.414, -3.6183),
    8: (-168.99, 0.088004, -0.50189, 0.72947, -0.66196, 0.29294, 0.008491, -0.017742),
    9: (-5.3109, -0.11226, 0.055526, 0.13367, -0.25565, 0.2002, -0.077556, 0.011897),
    10: (-58.658, -0.011196, -0.46723, 0.7256, -0.62111, 0.35023, -0.1137, 0.015338),
    11: (1.6535, 0.27152, -0.40767, 0.34509, -0.22986, 0.083969, -0.013628, 0.00069464),
    12: (-7.7581, 0.18397, 0.19765, -0.42073, 0.28023, -0.097478, 0.017612, -0.0012819),
    13: (-5.3515, -0.18009, 0.028841, -0.064833, 0.079604, -0.042788, 0.010878, -0.0010564),
    14: (-3.3491, -0.16907, 0.077868, -0.025766, 0.0054543, -0.0006695, 3.5496e-05, 1.3637e-07),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (INF, -0.814, None),  # 1
    (22.236, 0.224, 1.5444),
    (3.153, 0.59, None),
    (INF, 0.088, None),  # 4: stop
    (4.94, 0.67, 1.5444),  # 5
    (-2.788, 0.145, None),
    (-30.524, 0.23, 1.661),
    (8.861, 0.149, None),
    (2.965, 0.501, 1.5444),
    (3.633, 0.254, None),  # 10
    (4.116, 0.632, 1.5444),
    (-1.155, 0.14, None),
    (1.283, 0.349, 1.661),
    (0.591, 0.596, None),
    (INF, 0.21, 1.5168),  # 15
    (INF, 0.422, None),  # 16
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd=EPD, angle=0.0, distance=INF):
    lens = Optic("US11808922B2/embodiment-1")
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
lens = build(ROWS, angle=58.455)
out["ih"] = chief_ray_height(lens)
print(json.dumps(out))
