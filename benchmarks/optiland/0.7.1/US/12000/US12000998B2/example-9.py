"""US12000998B2/example-9: zoom lens, 16 elements, 14.4 to 23.3 mm, f/2.91. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 16

POSITIONS = {  # focal length, F-number, half field, d8, d12, d25, d30
    1: (14.4, 2.91, 78.532, 19.8415, 7.6288, 1.5037, 19.7474),
    2: (16.0, 2.91, None, 14.9293, 7.195, 1.6216, 21.9244),
    3: (18.0, 2.91, None, 10.0773, 6.5331, 1.7924, 24.6266),
    4: (23.3, 2.91, None, 1.6769, 5.0307, 1.9194, 32.2154),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    1: (0.0, 1.09229e-05, -1.69852e-08, 1.67481e-11, -8.8657e-15, 1.9287e-18),
    2: (-1.0, 9.21479e-06, 2.30867e-08, 1.30262e-11, -4.06315e-13, 4.844e-16),
    4: (0.3178, 1.27593e-05, -2.12909e-09, 9.99165e-11, 8.39923e-14, 6.414e-16),
    29: (0.0, -1.73924e-05, -5.17645e-08, 1.21697e-10, -2.2434e-12, 2.492e-15),
}  # fmt: skip


def rows(d8, d12, d25, d30):
    """Surfaces 1 to 32: radius, thickness, (index, Abbe number)."""
    return [
        (211.8265, 3.0, (1.58887, 61.13)),  # 1
        (15.9992, 11.618, None),
        (48.6821, 2.0, (1.82098, 42.5)),
        (25.714, 11.5301, None),
        (-43.5876, 1.5, (1.49782, 82.57)),  # 5
        (54.1333, 0.5681, None),
        (40.3289, 6.6, (1.625844, 34.24)),
        (-86.6, d8, None),
        (INF, 0.0, None),
        (36.9813, 1.1, (1.963, 24.11)),  # 10
        (19.6099, 4.3, (1.680196, 30.69)),
        (1248.2429, d12, None),
        (26.0906, 1.1, (1.84666, 23.8)),
        (17.5, 6.2, (1.489456, 69.86)),
        (1516.2872, 1.5382, None),  # 15
        (INF, 2.692, None),  # 16: stop
        (-46.0077, 1.1, (1.95375, 32.33)),
        (26.5003, 5.4, (1.84666, 23.8)),
        (-55.714, 0.3744, None),
        (INF, -0.3, None),  # 20
        (25.7684, 6.0, (1.49782, 82.57)),
        (-51.7236, 0.2, None),
        (53.1758, 1.1, (1.83481, 42.73)),
        (17.7067, 5.0, (1.49782, 82.57)),
        (-115.0285, d25, None),  # 25
        (57.482, 7.0, (1.49782, 82.57)),
        (-18.9711, 1.1, (1.83481, 42.73)),
        (69.6403, 3.9109, None),
        (-41.3607, 2.0, (1.860999, 37.1)),
        (-35.5329, d30, None),  # 30
        (INF, 1.6, (1.5168, 64.13)),
        (INF, 0.9492, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US12000998B2/example-9")
    lens.surfaces.add(index=0, thickness=INF)
    for i, (radius, thickness, glass) in enumerate(table, start=1):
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
    lens.surfaces.add(index=len(table) + 1)
    lens.set_aperture("EPD", epd)
    lens.fields.set_type("angle")
    lens.fields.add(y=0)
    lens.fields.add(y=angle)
    lens.wavelengths.add(WAVELENGTH, is_primary=True)
    return lens


def chief_ray_height(lens):
    lens.ray_tracer.set_aiming("robust")
    try:
        return abs(value(lens.trace_generic(0, 1, 0, 0, WAVELENGTH).y))
    except ValueError:  # no chief ray found
        return np.nan


out = {}
for position, (focal, f_number, angle, *spaces) in POSITIONS.items():
    table = rows(*spaces)
    lens = build(table, focal / f_number, angle or 0.0)
    out[f"f_{position}"] = value(lens.paraxial.f2())
    if angle:
        out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))
