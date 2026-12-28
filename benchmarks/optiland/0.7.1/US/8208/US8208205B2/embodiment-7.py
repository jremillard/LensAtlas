"""US8208205B2/embodiment-7: zoom lens, 5 elements, 5.15 to 14.61 mm, f/3.2 to 5.76. Optiland
0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 5

POSITIONS = {  # focal length, F-number, half field, d4, d10, d12
    1: (5.15, 3.2, 36.99, 10.34, 8.6, 0.99833),
    2: (9.88, 4.47, 21.44, 3.44, 12.68, 1.000593),
    3: (14.61, 5.76, 14.87, 1.0, 16.77, 1.006109),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    2: (-0.253301, 9.92721e-05, 5.19371e-05, -5.81921e-06, 1.07282e-07),
    3: (0.0, 3.41177e-04, 1.35873e-05, -1.29493e-06, 2.3739e-08),
    5: (0.0, -5.67773e-03, -5.52175e-04, -2.99405e-05, -6.66912e-06),
    6: (0.0, -7.61783e-03, -5.14016e-04, 0.0, 0.0),
    10: (0.0, 5.43558e-03, 4.75192e-04, 0.0, 0.0),
}  # fmt: skip


def rows(d4, d10, d12):
    """Surfaces 1 to 12: radius, thickness, (index, Abbe number)."""
    return [
        (-123.12, 1.0, (1.864, 40.6)),  # 1
        (4.844, 1.6, None),
        (10.481, 1.5, (2.0196, 21.5)),
        (28.36, d4, None),
        (4.77, 1.2, (1.55332, 71.7)),  # 5: stop
        (8.968, 0.1, None),
        (7.476, 1.2, (1.59201, 67)),
        (-6.99, 0.1, None),
        (43.381, 0.5, (1.7552, 27.5)),
        (6.181, d10, None),  # 10
        (INF, 1.0, (1.51633, 64.1)),
        (INF, d12, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US8208205B2/embodiment-7")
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
    lens = build(table, focal / f_number, angle)
    out[f"f_{position}"] = value(lens.paraxial.f2())
    out[f"bf_{position}"] = paraxial_focus(lens)
    out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))
