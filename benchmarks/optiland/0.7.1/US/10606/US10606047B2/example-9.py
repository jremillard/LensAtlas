"""US10606047B2/example-9: zoom lens, 19 elements, 16.4 to 34 mm, f/2.89. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 17

POSITIONS = {  # focal length, F-number, half field, d8, d16, d26, d34
    1: (16.4, 2.89, 53.7, 26.346, 3.0, 9.915, 39.318),
    2: (24.5, 2.9, None, 10.812, 10.824, 5.142, 49.232),
    3: (34.0, 2.89, None, 2.0, 14.289, 1.2, 65.386),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (0.0, 2.01132e-06, 2.29749e-10, -3.77587e-12, 4.80583e-15),
    2: (-1.0, 6.00527e-06, 7.03155e-09, 1.86429e-11, -6.86773e-14),
    3: (0.0, -4.66953e-06, 2.82914e-09, -1.27985e-11, -4.47305e-14),
    24: (0.0, -2.84048e-06, -2.44667e-11, 8.10427e-12, 8.75587e-16),
    34: (0.0, 9.32637e-06, 4.56571e-09, 4.948e-12, 6.31371e-15),
}  # fmt: skip


def rows(d8, d16, d26, d34):
    """Surfaces 1 to 34: radius, thickness, (index, Abbe number)."""
    return [
        (120.11174, 3.0, (1.7669, 46.9)),  # 1
        (18.42119, 13.635, None),
        (-200.0, 1.8, (1.7669, 46.9)),
        (150.83577, 3.187, None),
        (-71.42255, 1.7, (1.497, 81.7)),  # 5
        (48.3279, 1.2, None),
        (47.89535, 5.085, (1.7552, 27.6)),
        (-307.69627, d8, None),
        (78.39566, 3.691, (1.64769, 33.7)),
        (-136.82539, 0.1, None),  # 10
        (51.47266, 1.0, (1.84666, 23.8)),
        (22.82138, 4.835, (1.60342, 38)),
        (80.58386, 5.609, None),
        (49.88728, 6.745, (1.497, 81.7)),
        (-33.90595, 1.4, (1.84666, 23.8)),  # 15
        (-49.81662, d16, None),
        (INF, 3.263, None),  # 17: stop
        (-39.95312, 1.3, (1.90366, 31.3)),
        (64.01831, 0.1, None),
        (63.23831, 4.284, (1.84666, 23.8)),  # 20
        (-44.37778, 2.0, None),
        (-46.75918, 1.3, (1.804, 46.6)),
        (31.68983, 3.419, (1.80518, 25.4)),
        (114.35109, 1.5, None),
        (63.5648, 1.5, (1.5168, 63.9)),  # 25
        (86.50782, d26, None),
        (36.38921, 7.703, (1.497, 81.7)),
        (-41.41376, 0.1, None),
        (124.18153, 7.172, (1.497, 81.7)),
        (-28.0, 1.5, (1.7495, 35.2)),  # 30
        (342.75794, 0.5, None),
        (55.54397, 6.114, (1.497, 81.7)),
        (-70.97654, 2.0, (1.8061, 41)),
        (-134.68679, d34, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US10606047B2/example-9")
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
