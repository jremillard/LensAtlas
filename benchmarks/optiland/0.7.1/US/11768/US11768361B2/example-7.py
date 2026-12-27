"""US11768361B2/example-7: zoom lens, 21 elements, 30.42 to 180 mm, f/4 to 6.3. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 13  # not given in the patent

POSITIONS = {  # focal length, F-number, half field, d5, d12, d29, d32, d35
    1: (30.42, 4.0, 24.3, 0.75, 33.63, 8.33, 7.36, 12.22),
    2: (63.05, 5.6, None, 18.81, 16.84, 5.8, 15.55, 27.1),
    3: (180.0, 6.3, None, 55.75, 2.35, 1.5, 36.19, 39.24),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    25: (0.0, -5.95452e-07, 5.55283e-08, 1.28438e-10, -2.78022e-14, 2.32006e-15),
    26: (0.0, 1.68186e-05, 6.56287e-08, 1.50018e-10, 4.70835e-13, 1.81236e-15),
}  # fmt: skip


def rows(d5, d12, d29, d32, d35):
    """Surfaces 1 to 35: radius, thickness, (index, Abbe number)."""
    return [
        (73.114, 2.0, (1.71736, 29.5)),  # 1
        (53.75, 9.22, (1.497, 81.5)),
        (265.884, 0.15, None),
        (123.623, 4.38, (1.497, 81.5)),
        (521.726, d5, None),  # 5
        (140.486, 1.5, (2.001, 29.1)),
        (29.327, 7.61, None),
        (-137.779, 1.4, (1.53775, 74.7)),
        (32.226, 6.11, (1.89286, 20.4)),
        (-370.208, 6.29, None),  # 10
        (-43.812, 1.2, (1.834, 37.2)),
        (2951.301, d12, None),
        (INF, 0.4, None),  # 13: stop
        (28.167, 3.54, (1.65412, 39.7)),
        (-336.514, 1.08, None),  # 15
        (38.028, 6.16, (1.64769, 33.8)),
        (-50.895, 1.0, (1.95375, 32.3)),
        (31.311, 1.21, None),
        (36.919, 1.22, (1.95375, 32.3)),
        (19.637, 3.96, (1.6935, 50.8)),  # 20
        (-96.605, 1.89, None),
        (-30.254, 3.4, (1.8919, 37.1)),
        (-13.907, 1.5, (1.801, 35)),
        (375.894, 9.32, None),
        (65.535, 4.06, (1.58313, 59.4)),  # 25
        (-45.696, 11.95, None),
        (134.05, 1.5, (1.9165, 31.6)),
        (55.583, 9.68, (1.497, 81.5)),
        (-26.816, d29, None),
        (-772.801, 3.88, (2.00069, 25.5)),  # 30
        (-38.671, 1.35, (1.8919, 37.1)),
        (60.44, d32, None),
        (-34.241, 1.5, (1.8919, 37.1)),
        (608.875, 4.28, (1.92286, 18.9)),
        (-90.034, d35, None),  # 35
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US11768361B2/example-7")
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
