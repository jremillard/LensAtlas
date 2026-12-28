"""US11803042B2/example-3: zoom lens, 13 elements, 24.72 to 101.86 mm, f/4.12 to 7.31. Optiland
0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 14

POSITIONS = {  # focal length, F-number, half field, d2, d8, d21, d23, d25
    1: (24.72, 4.12, 38.84, 1.53, 25.23, 13.88, 0.8, 12.76),
    2: (65.83, 6.48, 18.19, 19.74, 4.26, 13.44, 1.88, 37.24),
    3: (101.86, 7.31, 11.99, 34.93, 0.7, 11.57, 21.34, 35.25),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    22: (0.0, -1.605e-04, 1.12383e-06, -3.58608e-09, -2.1052e-11, 9.22479e-14),
    23: (0.0, -1.46476e-04, 1.04435e-06, -5.00787e-09, 6.37441e-12, 2.98275e-15),
}  # fmt: skip


def rows(d2, d8, d21, d23, d25):
    """Surfaces 1 to 27: radius, thickness, (index, Abbe number)."""
    return [
        (58.828, 6.4, (1.651, 56.2)),  # 1
        (446.648, d2, None),
        (156.813, 1.2, (1.95375, 32.3)),
        (16.504, 8.15, None),
        (-64.951, 1.0, (1.70154, 41.2)),  # 5
        (39.312, 0.17, None),
        (29.79, 4.9, (1.963, 24.1)),
        (-2376.14, d8, None),
        (35.315, 2.3, (2.00069, 25.5)),
        (1240.313, 0.82, None),  # 10
        (14.383, 4.5, (1.51742, 52.4)),
        (-52.935, 0.7, (1.7552, 27.5)),
        (14.465, 3.16, None),
        (INF, 1.52, None),  # 14: stop
        (19.259, 0.7, (1.91082, 35.3)),  # 15
        (12.159, 4.0, (1.54814, 45.8)),
        (-54.219, 0.8, None),
        (24.276, 1.9, (1.59282, 68.6)),
        (177.532, 2.5, None),
        (60.401, 0.7, (1.963, 24.1)),  # 20
        (17.042, d21, None),
        (-136.713, 2.0, (1.51823, 58.9)),
        (201.815, d23, None),
        (76.787, 3.6, (1.94595, 18)),
        (-897.776, d25, None),  # 25
        (INF, 1.5, (1.51633, 64.1)),
        (INF, 1.12, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US11803042B2/example-3")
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
    # From surface 25, the last one with power, with the plates as thickness / index.
    out[f"bf_{position}"] = paraxial_focus(lens) + (
        sum(t / (glass[0] if glass else 1) for _, t, glass in table[24:-1])
    )
    out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))
