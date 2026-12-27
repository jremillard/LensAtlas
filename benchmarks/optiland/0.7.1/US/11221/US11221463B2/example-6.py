"""US11221463B2/example-6: zoom lens, 14 elements, 8.17 to 24.51 mm, f/4.08. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 12

POSITIONS = {  # focal length, F-number, half field, d9, d11, d21
    1: (8.17, 4.08, 57.205, 26.87, 23.23, 1.0),
    2: (14.15, 4.08, None, 8.8, 13.75, 16.03),
    3: (24.51, 4.08, None, 1.65, 4.19, 38.02),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (0.0, 2.00138e-05, -1.07333e-07, 1.35454e-10, -3.01279e-13),
    4: (-0.787, 1.61586e-06, -7.85133e-08, -3.61497e-10, 7.87373e-13),
    10: (0.0, -7.50671e-06, 9.04725e-08, 0.0, 0.0),
    11: (0.0, -1.4548e-07, 9.2358e-08, 0.0, 0.0),
    13: (0.0, -2.91531e-06, 2.76021e-08, -1.2732e-12, 0.0),
    14: (0.0, 6e-05, 1.02479e-07, 5.41004e-11, 0.0),
    22: (0.0, 1.5229e-06, 1.82822e-07, 0.0, 0.0),
    23: (0.0, 3e-05, 1.81443e-07, 0.0, 0.0),
}  # fmt: skip


def rows(d9, d11, d21):
    """Surfaces 1 to 25: radius, thickness, (index, Abbe number)."""
    return [
        (212.452, 2.4, (1.7725, 49.6)),  # 1
        (22.17, 0.2, None),
        (19.826, 2.0, (1.7432, 49.34)),
        (11.685, 13.3, None),
        (-54.599, 1.8, (1.437, 95.1)),  # 5
        (50.861, 4.8, (1.90043, 37.37)),
        (-56.165, 1.5, None),
        (-33.708, 1.0, (1.59522, 67.74)),
        (148.314, d9, None),
        (33.363, 2.5, (1.55332, 71.68)),  # 10
        (429.831, d11, None),
        (INF, 1.3, None),  # 12: stop
        (16.836, 12.15, (1.497, 81.54)),
        (-85.176, 0.3, None),
        (52.642, 1.7, (1.437, 95.1)),  # 15
        (-36.823, 1.0, (1.816, 46.62)),
        (18.687, 0.9, None),
        (21.198, 2.5, (1.497, 81.61)),
        (-19.375, 0.9, (1.816, 46.62)),
        (51.22, 3.53, (1.54072, 47.23)),  # 20
        (-16.466, d21, None),
        (51.776, 4.0, (1.4971, 81.56)),
        (-38.376, 0.94, None),
        (-75.943, 1.5, (2.001, 29.13)),
        (44368.709, 16.51, None),  # 25
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US11221463B2/example-6")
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
