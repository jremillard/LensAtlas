"""US11221463B2/example-9: zoom lens, 12 elements, 8.16 to 24.5 mm, f/4.08. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 10

POSITIONS = {  # focal length, F-number, half field, d7, d9, d18
    1: (8.16, 4.08, 57.21, 25.74, 28.73, 2.0),
    2: (14.14, 4.08, None, 8.67, 15.86, 15.37),
    3: (24.5, 4.08, None, 2.0, 4.79, 35.91),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (0.0, 3.09903e-05, -3.99054e-08, -7.62653e-16, -1.63243e-13),
    4: (-0.822, 1.11404e-05, 7.80828e-08, -1.13114e-09, 1.2337e-12),
    8: (0.0, -6.44544e-06, 9.3272e-08, 0.0, 0.0),
    9: (0.0, -1.4548e-07, 9.2358e-08, 0.0, 0.0),
    11: (0.0, -4.96485e-06, 6.59692e-08, -5.9962e-10, 0.0),
    12: (0.0, 3.2339e-05, -9.37876e-08, -1.87194e-09, 0.0),
    19: (0.0, -4.98509e-06, 0.0, 0.0, 0.0),
    20: (0.0, 1.4836e-05, 0.0, 0.0, 0.0),
}  # fmt: skip


def rows(d7, d9, d18):
    """Surfaces 1 to 22: radius, thickness, (index, Abbe number)."""
    return [
        (87.089, 2.4, (1.7725, 49.6)),  # 1
        (17.65, 5.0, None),
        (33.81, 2.5, (1.7432, 49.34)),
        (13.943, 10.84, None),
        (-30.694, 1.8, (1.437, 95.1)),  # 5
        (37.681, 4.7, (1.883, 40.76)),
        (-141.997, d7, None),
        (46.997, 2.59, (1.55332, 71.68)),
        (978.999, d9, None),
        (INF, 1.3, None),  # 10: stop
        (15.422, 8.18, (1.497, 81.54)),
        (-36.365, 1.53, None),
        (145.373, 3.81, (1.54072, 47.23)),
        (-11.16, 0.9, (1.816, 46.62)),
        (13.886, 6.36, (1.497, 81.61)),  # 15
        (-16.582, 0.3, None),
        (37.219, 0.8, (1.816, 46.62)),
        (23.131, d18, None),
        (124.447, 4.8, (1.4971, 81.56)),
        (-22.24, 1.0, None),  # 20
        (-24.187, 1.5, (1.90366, 31.32)),
        (-38.662, 15.24, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US11221463B2/example-9")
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
