"""Wide-angle lens, 4 elements, 1.217 mm, f/2.05. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 4
EPD = 0.593659

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    2: (-33.638, 1.2039, -6.5444, 60.213, -512.69, 3288.0, -14030.0, 36601.0, -52397.0, 31430.0),
    3: (-9.5611, 6.9613, -40.468, 1172.6, -29757.0, 460630.0, -4176900.0, 22930000.0, -73203000.0, 109160000.0),
    5: (-943.34, 0.38571, 3.0435, -288.62, 7485.0, -101200.0, 810430.0, -4092400.0, 12853000.0, -19479000.0),
    6: (638.25, -5.0576, 32.222, -227.91, 1244.9, -4739.3, 12024.0, -19961.0, 18672.0, -3974.7),
    7: (-9.583, 0.15268, -1.6595, 14.149, -65.597, 216.29, -493.57, 666.66, -450.69, 107.49),
    8: (-1.3905, 2.6447, -20.448, 113.31, -426.18, 1165.4, -2272.8, 2887.0, -2103.7, 676.45),
    9: (-326.72, 0.35218, -26.369, 214.18, -989.2, 2995.2, -6064.4, 7852.9, -5805.8, 1846.8),
    10: (-0.85224, -4.0071, 15.617, -48.404, 113.54, -198.2, 245.58, -200.06, 94.973, -19.712),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (INF, -0.679, None),  # 1
    (1.816, 0.368, 1.6153),
    (0.558, 0.311, None),
    (INF, -0.002, None),  # 4: stop
    (5.493, 0.485, 1.5346),  # 5
    (82.84, 0.056, None),
    (0.601, 0.739, 1.5346),
    (-0.62, 0.037, None),
    (3.378, 0.231, 1.67),
    (0.564, 0.33, None),  # 10
    (INF, 0.61, 1.5168),
    (INF, 0.19, None),  # 12
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd=EPD, angle=0.0, distance=INF):
    lens = Optic("US11467373B2/embodiment-2")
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
lens = build(ROWS, angle=52.2)
out["ih"] = chief_ray_height(lens)
print(json.dumps(out))
