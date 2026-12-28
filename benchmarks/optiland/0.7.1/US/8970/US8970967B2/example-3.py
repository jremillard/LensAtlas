"""US8970967B2/example-3: zoom lens, 17 elements, 24.7 to 68 mm, f/3.59 to 4.12. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 15

POSITIONS = {  # focal length, F-number, half field, d6, d14, d21, d26, d30
    1: (24.7, 3.59, 41.22, 57.94, 1.3, 17.8, 2.78, 6.98),
    2: (37.28, 3.79, 30.13, 27.94, 4.97, 15.1, 5.58, 14.0),
    3: (68.0, 4.12, 17.65, 0.36, 16.15, 4.88, 12.68, 16.73),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    1: (0.0, 1.55731e-06, 6.23483e-11, -6.00103e-13, 6.2275e-16, -2.0121e-19),
    32: (0.0, 7.30394e-07, -1.26882e-08, 7.09168e-11, -1.88617e-13, 1.93492e-16),
}  # fmt: skip


def rows(d6, d14, d21, d26, d30):
    """Surfaces 1 to 32: radius, thickness, (index, Abbe number)."""
    return [
        (144.47, 2.5, (1.7725, 49.6)),  # 1
        (31.821, 12.85, None),
        (-323.099, 2.3, (1.7725, 49.6)),
        (63.648, 0.2, None),
        (54.54, 5.54, (1.84666, 23.8)),  # 5
        (143.98, d6, None),
        (-797.923, 1.9, (1.8061, 33.3)),
        (59.238, 0.1, (1.61932, 15.1)),
        (47.576, 5.99, (1.7725, 49.6)),
        (-126.355, 0.15, None),  # 10
        (93.158, 2.81, (1.83481, 42.7)),
        (-1025.615, 0.15, None),
        (42.534, 3.74, (1.6968, 55.5)),
        (737.814, d14, None),
        (INF, 2.21, None),  # 15: stop
        (-120.919, 1.3, (1.883, 40.8)),
        (45.635, 2.49, None),
        (-242.784, 1.3, (1.6968, 55.5)),
        (38.739, 3.86, (1.80809, 22.8)),
        (-163.345, 0.69, None),  # 20
        (INF, d21, None),
        (185.005, 1.3, (1.84666, 23.8)),
        (24.017, 6.06, (1.497, 81.5)),
        (-59.008, 0.15, None),
        (32.381, 4.83, (1.6516, 58.5)),  # 25
        (-109.79, d26, None),
        (3412.453, 3.2, (1.84666, 23.8)),
        (-43.99, 0.39, None),
        (-50.008, 1.2, (1.83481, 42.7)),
        (26.054, d30, None),  # 30
        (58.436, 6.0, (1.58313, 59.4)),
        (-106.244, 39.7, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US8970967B2/example-3")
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
