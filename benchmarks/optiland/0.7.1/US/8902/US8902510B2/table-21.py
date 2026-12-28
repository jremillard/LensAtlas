"""US8902510B2/table-21: zoom lens, 9 elements, 5.14 to 14.89 mm, f/2.8 to 4.5. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 10

POSITIONS = {  # focal length, F-number, half field, d9, d17, d21
    1: (5.14, 2.8, 46.0, 24.161, 9.998, 0.529257),
    2: (10.01, 3.6, 25.4, 8.022, 15.997, 0.527909),
    3: (14.89, 4.5, 17.5, 2.432, 22.015, 0.527525),
}

ASPHERES = {  # surface: K, A4, A6, A8
    3: (0.0, -6.151e-05, -1.687e-07, -2.832e-09),
    11: (0.0, -4.515e-05, -6.491e-07, 0.0),
    12: (0.0, 2.141e-04, -3.737e-06, 9.595e-08),
    16: (0.0, 3.267e-04, -6.583e-06, 0.0),
    17: (0.0, 4.926e-04, 5.546e-06, 0.0),
}  # fmt: skip


def rows(d9, d17, d21):
    """Surfaces 1 to 21: radius, thickness, (index, Abbe number)."""
    return [
        (20.31, 1.637, (1.804, 39.7)),  # 1
        (15.604, 0.2, (1.52972, 42.7)),
        (12.698, 1.505, None),
        (18.24, 1.2, (1.83481, 41.5)),
        (8.984, 4.375, None),  # 5
        (-70.473, 1.518, (1.7725, 49.6)),
        (13.085, 3.0, None),
        (19.22, 2.562, (1.84666, 23.8)),
        (163.157, d9, None),
        (INF, 1.0, None),  # 10: stop
        (8.612, 5.11, (1.497, 81.6)),
        (-47.815, 0.297, None),
        (16.646, 3.694, (1.497, 81.6)),
        (-14.006, 2.02, (1.834, 37.3)),
        (11.153, 0.278, None),  # 15
        (14.185, 2.41, (1.55332, 71.7)),
        (-19.638, d17, None),
        (INF, 0.5, (1.51633, 64.1)),
        (INF, 0.62, None),
        (INF, 0.5, (1.51633, 64.1)),  # 20
        (INF, d21, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US8902510B2/table-21")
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
