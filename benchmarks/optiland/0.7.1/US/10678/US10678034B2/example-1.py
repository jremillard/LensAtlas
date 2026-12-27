"""US10678034B2/example-1: zoom lens, 18 elements, 16.4 to 34 mm, f/2.85. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 17

POSITIONS = {  # focal length, F-number, half field, d8, d13, d16, d24, d32
    1: (16.4, 2.85, 53.9, 25.6, 5.565, 3.0, 12.0, 27.426),
    2: (23.5, 2.84, None, 10.0, 12.41, 9.997, 5.006, 36.177),
    3: (34.0, 2.85, None, 2.0, 5.867, 14.864, 1.2, 49.659),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (0.0, 2.21315e-06, -2.13704e-09, -5.22294e-12, 7.8963e-15),
    2: (-1.0, 9.8661e-06, -4.32155e-09, 1.14702e-10, -3.66795e-13),
    3: (0.0, -2.67699e-06, 1.28816e-10, 4.17268e-11, -1.97814e-13),
    24: (0.0, -1.85215e-06, 1.82819e-10, 7.49821e-12, -1.11725e-14),
    32: (0.0, 1.6769e-05, 8.61235e-09, 1.61417e-11, 9.86306e-15),
}  # fmt: skip


def rows(d8, d13, d16, d24, d32):
    """Surfaces 1 to 32: radius, thickness, (index, Abbe number)."""
    return [
        (144.72719, 3.0, (1.7669, 46.9)),  # 1
        (16.78385, 12.144, None),
        (-146.50988, 1.7, (1.7669, 46.9)),
        (112.0799, 2.219, None),
        (-201.75172, 1.7, (1.497, 81.7)),  # 5
        (50.54104, 1.2, None),
        (47.54818, 5.221, (1.7552, 27.6)),
        (-219.28043, d8, None),
        (46.75733, 3.989, (1.64769, 33.7)),
        (-272.45513, 0.1, None),  # 10
        (50.36118, 1.0, (1.84666, 23.8)),
        (19.87141, 4.835, (1.60342, 38)),
        (62.52826, d13, None),
        (48.51662, 6.297, (1.497, 81.7)),
        (-35.93964, 1.4, (1.84666, 23.8)),  # 15
        (-54.11218, d16, None),
        (INF, 3.263, None),  # 17: stop
        (-42.29429, 1.3, (1.90366, 31.3)),
        (142.58723, 0.1, None),
        (81.26353, 3.89, (1.84666, 23.8)),  # 20
        (-56.98684, 2.0, None),
        (-67.55578, 1.3, (1.804, 46.6)),
        (33.77804, 3.516, (1.80518, 25.4)),
        (150.14014, d24, None),
        (32.07862, 7.401, (1.497, 81.7)),  # 25
        (-48.27408, 0.1, None),
        (44.80816, 8.054, (1.497, 81.7)),
        (-28.0, 1.5, (1.7495, 35.2)),
        (112.01929, 0.5, None),
        (60.44099, 6.3, (1.497, 81.7)),  # 30
        (-60.0, 2.0, (1.8061, 41)),
        (983.65534, d32, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US10678034B2/example-1")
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
