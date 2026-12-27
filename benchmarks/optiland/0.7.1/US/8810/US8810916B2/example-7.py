"""US8810916B2/example-7: zoom lens, 10 elements, 8.76 to 59.59 mm, f/4.98 to 6.34. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 9

POSITIONS = {  # focal length, F-number, half field, d3, d8, d11, d14, d16
    1: (8.76, 4.98, 35.26, 0.32, 9.37, 10.26, 0.63, 5.37),
    2: (22.49, 5.59, None, 7.17, 3.03, 5.35, 6.82, 3.58),
    3: (59.59, 6.34, None, 14.43, 0.53, 0.32, 8.57, 2.11),
}

ASPHERES = {  # surface: K, A4, A6, A8
    3: (0.0, 6.71509e-06, 0.0, 0.0),
    10: (-8.887, 2.5422e-04, -5.6325e-06, 0.0),
    12: (0.0, -1.78527e-04, 1.25518e-06, 7.99258e-08),
}  # fmt: skip


def rows(d3, d8, d11, d14, d16):
    """Surfaces 1 to 21: radius, thickness, (index, Abbe number)."""
    return [
        (17.092, 0.69, (1.92286, 20.88)),  # 1
        (11.685, 2.09, (1.7432, 49.34)),
        (207.393, d3, None),
        (164.069, 0.63, (1.883, 40.76)),
        (6.908, 1.81, None),  # 5
        (-12.196, 0.63, (1.788, 47.37)),
        (5.313, 1.67, (1.84666, 23.78)),
        (40.51, d8, None),
        (INF, 0.63, None),  # 9: stop
        (14.023, 1.17, (1.58313, 59.38)),  # 10
        (-20.051, d11, None),
        (15.871, 2.89, (1.497, 81.54)),
        (-5.848, 0.63, (1.883, 40.76)),
        (-8.692, d14, None),
        (-38.291, 0.63, (1.92286, 20.88)),  # 15
        (12.287, d16, None),
        (INF, 0.0, None),
        (37.408, 2.03, (1.75211, 25.05)),
        (-18.946, 15.62, None),
        (INF, 1.13, (1.51633, 64.14)),  # 20
        (INF, 1.18, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US8810916B2/example-7")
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
