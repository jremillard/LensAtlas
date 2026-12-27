"""US12663611B2/example-2: camera lens, 18 elements, 102 mm, f/2.87. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 10
EPD = 102 / 2.87
HALF_FIELD = 12.21

ROWS = [  # radius, thickness, (index, Abbe number)
    (73.362, 5.3, (1.6968, 55.52)),  # 1
    (-109.7468, 8.2, None),
    (-46.1075, 1.0, (1.84666, 23.8)),
    (26.5543, 7.524, (1.92286, 20.88)),
    (-145.9538, 0.887, None),  # 5
    (-339.5091, 4.12, (1.59319, 67.9)),
    (-38.3498, 1.0, (1.71736, 29.57)),
    (49.2404, 6.944, (1.804, 46.6)),
    (-43.5214, 2.0, None),
    (INF, 2.0, None),  # 10: stop
    (219.1588, 1.0, (1.834, 37.18)),
    (26.1206, 3.581, None),
    (-165.9036, 1.0, (1.6516, 58.62)),
    (62.1595, 0.2, None),
    (42.0615, 2.965, (1.94594, 17.98)),  # 15
    (156.1083, 29.363, None),
    (51.1323, 1.0, (1.94594, 17.98)),
    (29.4695, 7.0, (1.816, 46.59)),
    (-100.5432, 2.0, None),
    (202.927, 1.0, (1.59349, 67)),  # 20
    (67.0793, 2.32, None),
    (372.03, 1.0, (1.816, 46.59)),
    (22.8082, 4.271, (1.94594, 17.98)),
    (30.7973, 2.0, None),
    (32.4194, 2.177, (2.00069, 25.46)),  # 25
    (20.5772, 10.299, (1.834, 37.18)),
    (-230.0301, 2.427, None),
    (-48.5548, 1.0, (1.84666, 23.8)),
    (-1535.4051, 0.2, None),
    (80.9334, 2.419, (1.816, 46.59)),  # 30
    (147.0046, 33.259264, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10
    6: (0.0, -5.87404e-06, -2.70092e-09, 2.4029e-12, -5.67289e-15),
    17: (0.0, 2.80605e-07, 3.18648e-09, 2.4029e-12, 4.66027e-14),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US12663611B2/example-2")
lens.surfaces.add(index=0, thickness=INF)
for i, (radius, thickness, glass) in enumerate(ROWS, start=1):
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
        material=AbbeMaterial(*glass, model="buchdahl") if glass else "air",
        is_stop=i == STOP,
        **extra,
    )
lens.surfaces.add(index=len(ROWS) + 1)
lens.set_aperture("EPD", EPD)
lens.fields.set_type("angle")
lens.fields.add(y=0)
lens.fields.add(y=HALF_FIELD)
lens.wavelengths.add(WAVELENGTH, is_primary=True)
lens.ray_tracer.set_aiming("robust")


def paraxial_focus(lens):
    """Distance from the last surface of the table, for light parallel to the axis."""
    y, u = lens.paraxial.marginal_ray()
    return -value(y[-2]) / value(u[-2])


def chief_ray_height(lens):
    try:
        return abs(value(lens.trace_generic(0, 1, 0, 0, WAVELENGTH).y))
    except ValueError:  # no chief ray found
        return np.nan


out = {"f": value(lens.paraxial.f2())}
out["bf"] = paraxial_focus(lens)
out["ih"] = chief_ray_height(lens)
print(json.dumps(out))
