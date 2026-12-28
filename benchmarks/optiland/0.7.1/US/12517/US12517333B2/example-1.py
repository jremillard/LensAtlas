"""US12517333B2/example-1: zoom lens, 8 elements, 24.71 to 48.53 mm, f/4.63 to 6.48. Optiland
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

POSITIONS = {  # focal length, F-number, half field, d6, d14, d16, d18
    1: (24.71, 4.63, 36.23, 27.85, 10.04, 11.24, 16.94),
    2: (35.01, 5.66, 29.55, 11.87, 10.38, 10.91, 25.84),
    3: (48.53, 6.48, 23.08, 1.02, 10.3, 10.98, 37.19),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    3: (0.0, 2.06228e-06, -3.09541e-09, 7.24904e-11, -3.07809e-13, 9.19241e-16),
    17: (0.0, -1.01775e-04, 1.71677e-07, 1.83977e-10, -1.16025e-11, 2.80092e-14),
    18: (0.0, -9.00719e-05, 2.07355e-07, -1.21619e-10, -4.95038e-12, 1.35424e-14),
}  # fmt: skip


def rows(d6, d14, d16, d18):
    """Surfaces 1 to 18: radius, thickness, (index, Abbe number)."""
    return [
        (238.756, 1.4, (1.63854, 55.4)),  # 1
        (18.479, 7.21, None),
        (994.673, 3.7, (1.5311, 55.9)),
        (56.399, 0.3, None),
        (28.004, 3.6, (1.69895, 30.1)),  # 5
        (65.231, d6, None),
        (21.644, 3.0, (1.90366, 31.3)),
        (-709.102, 2.6, None),
        (-102.707, 0.7, (1.84666, 23.9)),
        (16.164, 0.37, None),  # 10
        (26.583, 2.05, (1.7725, 49.6)),
        (-76.939, 2.0, None),
        (INF, 6.15, None),  # 13: stop
        (INF, d14, None),
        (-65.961, 2.95, (1.48749, 70.2)),  # 15
        (-21.205, d16, None),
        (-90.404, 3.5, (1.5311, 55.9)),
        (-1111.779, d18, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US12517333B2/example-1")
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
