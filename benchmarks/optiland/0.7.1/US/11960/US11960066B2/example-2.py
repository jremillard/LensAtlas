"""US11960066B2/example-2: zoom lens, 13 elements, 9.27 to 66 mm, f/2.92. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 13

POSITIONS = {  # focal length, F-number, half field, d5, d12, d20, d22, d24
    1: (9.27, 2.92, 41.18, 1.0, 21.37, 2.74, 3.59, 11.1),
    2: (25.02, 2.92, None, 15.88, 6.03, 7.09, 12.45, 9.23),
    3: (66.0, 2.92, None, 40.84, 3.87, 5.35, 21.01, 8.22),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    14: (0.0, -3.19336e-05, 2.75554e-08, 8.65981e-10, -4.45959e-11, 0.0),
    15: (0.0, -3.32402e-05, 2.70013e-07, -9.74804e-10, -4.38601e-11, 0.0),
    19: (0.0, -1.24687e-04, -1.46779e-08, -2.71966e-09, 7.08977e-11, -2.2143e-12),
    20: (0.0, 3.46001e-05, -4.17983e-07, 6.61896e-09, -8.28361e-11, -9.12824e-13),
    21: (0.0, -1.41421e-05, 1.31038e-07, 3.35676e-08, -5.80528e-10, -4.18368e-12),
    22: (0.0, -4.16982e-05, 9.65766e-07, 1.61197e-09, -2.42704e-10, 0.0),
    23: (0.0, -5.15783e-05, -8.15623e-08, 3.11409e-09, -2.21549e-11, 0.0),
    24: (0.0, -2.28395e-05, -8.86433e-08, 3.4475e-09, -2.40365e-11, 0.0),
}  # fmt: skip


def rows(d5, d12, d20, d22, d24):
    """Surfaces 1 to 24: radius, thickness, (index, Abbe number)."""
    return [
        (83.118, 1.4, (1.84666, 23.8)),  # 1
        (56.427, 6.85, (1.497, 81.5)),
        (-1326.263, 0.2, None),
        (48.649, 5.26, (1.59349, 67)),
        (148.191, d5, None),  # 5
        (183.953, 0.8, (1.755, 52.3)),
        (11.681, 5.86, None),
        (-51.451, 0.8, (1.437, 95.1)),
        (13.472, 3.67, (2.00069, 25.5)),
        (34.94, 1.76, None),  # 10
        (-35.851, 0.9, (1.6935, 53.2)),
        (892.261, d12, None),
        (INF, 1.0, None),  # 13: stop
        (18.698, 3.68, (1.59201, 67)),
        (-155.4, 2.76, None),  # 15
        (26.703, 5.55, (1.59349, 67)),
        (-12.422, 1.0, (1.74951, 35.3)),
        (18.379, 1.68, None),
        (14.044, 5.71, (1.61997, 63.9)),
        (-17.299, d20, None),  # 20
        (-87.154, 0.95, (1.6968, 55.5)),
        (13.514, d22, None),
        (66.645, 3.62, (1.8515, 40.8)),
        (-24.723, d24, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US11960066B2/example-2")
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
