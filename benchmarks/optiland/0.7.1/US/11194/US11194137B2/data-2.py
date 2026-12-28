"""US11194137B2/data-2: zoom lens, 15 elements, 8.05 to 15.21 mm, f/3.79 to 4.59. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 17

POSITIONS = {  # focal length, F-number, half field, d10, d28
    1: (8.05, 3.79, 88.65, 21.89, 21.01),
    2: (15.21, 4.59, None, 5.61, 35.69),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    9: (0.0, 4.73829e-07, 5.15267e-08, -4.3438e-10, 3.47894e-12),
    15: (0.0, -6.78871e-05, 1.91141e-07, -4.72531e-09, 6.39557e-11),
}  # fmt: skip


def rows(d10, d28):
    """Surfaces 1 to 28: radius, thickness, (index, Abbe number)."""
    return [
        (55.936, 2.0, (1.7725, 49.6)),  # 1
        (12.536, 11.83, None),
        (162.258, 1.2, (1.76385, 48.5)),
        (30.248, 5.02, None),
        (-46.631, 1.0, (1.76385, 48.5)),  # 5
        (42.873, 0.15, None),
        (30.728, 4.96, (1.7876, 23.4)),
        (-37.223, 2.13, None),
        (-32.812, 1.0, (1.68893, 31.1)),
        (-157.802, d10, None),  # 10
        (INF, 1.58, None),
        (24.858, 3.81, (1.60342, 38)),
        (-9.286, 0.6, (1.90315, 29.8)),
        (-78.312, 0.5, None),
        (34.215, 2.97, (1.58313, 59.4)),  # 15
        (-14.358, 1.97, None),
        (INF, 2.23, None),  # 17: stop
        (32.205, 1.61, (1.80809, 22.8)),
        (-61.211, 0.5, (1.8044, 39.6)),
        (15.056, 2.54, None),  # 20
        (-29.004, 0.6, (1.85478, 24.8)),
        (20.886, 4.06, (1.5927, 35.3)),
        (-28.837, 0.15, None),
        (283.566, 1.89, (1.5927, 35.3)),
        (-125.496, 0.15, None),  # 25
        (23.175, 0.9, (1.83481, 42.7)),
        (14.669, 5.1, (1.59522, 67.7)),
        (-709.918, d28, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US11194137B2/data-2")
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
