"""US11960066B2/example-3: zoom lens, 20 elements, 24.97 to 232.79 mm, f/4.12 to 6.4. Optiland
0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 13

POSITIONS = {  # focal length, F-number, half field, d5, d12, d23, d28, d31, d34
    1: (24.97, 4.12, 41.55, 1.35, 24.6, 8.41, 4.31, 15.11, 12.99),
    2: (85.37, 5.66, None, 33.29, 10.03, 2.97, 4.1, 15.31, 41.24),
    3: (232.79, 6.4, None, 61.98, 2.26, 0.95, 1.33, 18.09, 52.16),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    24: (0.0, -1.47986e-05, 4.76484e-08, 0.0, 0.0, 0.0),
    25: (0.0, 2.38781e-05, 3.36467e-08, -1.25459e-10, 1.78308e-12, -5.29676e-15),
}  # fmt: skip


def rows(d5, d12, d23, d28, d31, d34):
    """Surfaces 1 to 34: radius, thickness, (index, Abbe number)."""
    return [
        (137.13, 1.85, (2.001, 29.1)),  # 1
        (77.212, 8.0, (1.497, 81.5)),
        (-576.767, 0.15, None),
        (73.139, 6.0, (1.618, 63.4)),
        (640.146, d5, None),  # 5
        (234.39, 1.46, (1.8515, 40.8)),
        (24.687, 4.95, None),
        (-64.697, 1.22, (1.788, 47.4)),
        (26.551, 4.64, (1.89286, 20.4)),
        (-188.141, 1.53, None),  # 10
        (-35.617, 1.13, (1.7725, 49.6)),
        (-122.937, d12, None),
        (INF, 0.4, None),  # 13: stop
        (26.891, 4.07, (1.762, 40.1)),
        (-1337.44, 0.15, None),  # 15
        (37.497, 4.63, (1.56732, 42.8)),
        (-38.643, 0.82, (1.834, 37.2)),
        (29.821, 2.75, None),
        (33.11, 0.8, (2.00069, 25.5)),
        (17.901, 4.35, (1.72, 43.7)),  # 20
        (-296.974, 2.63, None),
        (-27.276, 0.8, (1.90366, 31.3)),
        (-70.6, d23, None),
        (32.376, 5.72, (1.497, 81.5)),
        (-39.478, 0.15, None),  # 25
        (826.864, 1.4, (1.85478, 24.8)),
        (141.19, 5.28, (1.59282, 68.6)),
        (-31.712, d28, None),
        (83.236, 2.37, (1.6398, 34.5)),
        (-217.841, 1.0, (1.63854, 55.4)),  # 30
        (23.212, d31, None),
        (-46.541, 1.32, (1.7725, 49.6)),
        (79.652, 4.36, (1.84666, 23.8)),
        (-121.577, d34, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US11960066B2/example-3")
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


def paraxial_focus(lens):
    """Distance from the last surface of the table, for light parallel to the axis."""
    y, u = lens.paraxial.marginal_ray()
    return -value(y[-2]) / value(u[-2])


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
    out[f"bf_{position}"] = paraxial_focus(lens)
    if angle:
        out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))
