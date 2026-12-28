"""US12572001B2/embodiment-4: zoom lens, 12 elements, 16 to 29.17 mm, f/4.6 to 5.66. Optiland
0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 12

POSITIONS = {  # focal length, F-number, half field, d8, d12, d17, d19, d21, d23
    1: (16.0, 4.6, 48.58, 22.55, 4.71, 2.26, 5.43, 7.84, 13.04),
    2: (20.22, 4.97, 45.05, 12.93, 4.81, 2.44, 4.78, 7.24, 19.2),
    3: (29.17, 5.66, 36.57, 1.2, 4.91, 3.69, 3.15, 4.07, 30.42),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    21: (0.0, 6.79219e-05, 1.06797e-07, 1.34694e-09, -5.68552e-12),
}  # fmt: skip


def rows(d8, d12, d17, d19, d21, d23):
    """Surfaces 1 to 23: radius, thickness, (index, Abbe number)."""
    return [
        (40.925, 1.8, (2.0509, 26.9)),  # 1
        (21.334, 4.87, None),
        (79.995, 1.4, (1.95375, 32.3)),
        (24.034, 4.47, None),
        (-91.221, 1.3, (1.497, 81.5)),  # 5
        (31.289, 2.0, None),
        (59.784, 3.91, (1.82097, 22.5)),
        (-85.008, d8, None),
        (100.0, 1.0, (1.6398, 34.5)),
        (20.0, 2.47, (1.88645, 38.8)),  # 10
        (-90.366, 3.0, None),
        (INF, d12, None),  # 12: stop
        (15.735, 3.66, (1.52647, 69.8)),
        (-17.484, 0.59, None),
        (-16.171, 1.0, (1.90043, 37.4)),  # 15
        (44.055, 5.1, (1.497, 81.5)),
        (-13.352, d17, None),
        (-14.286, 1.1, (1.87587, 39.9)),
        (-74.875, d19, None),
        (5903.921, 2.85, (1.497, 81.5)),  # 20
        (-33.757, d21, None),
        (-98.558, 3.58, (1.804, 46.5)),
        (-45.0, d23, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US12572001B2/embodiment-4")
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
