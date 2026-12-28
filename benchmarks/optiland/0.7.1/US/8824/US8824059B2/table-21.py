"""US8824059B2/table-21: zoom lens, 9 elements, 5.14 to 14.86 mm, f/2.8 to 4.6. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 10

POSITIONS = {  # focal length, F-number, half field, d7, d9, d17, d21
    1: (5.14, 2.8, 46.4, 3.5, 23.405, 10.447, 0.528605),
    2: (10.0, 3.7, 25.7, 2.638, 7.791, 17.013, 0.529159),
    3: (14.86, 4.6, 17.6, 2.473, 2.533, 23.39, 0.526322),
}

ASPHERES = {  # surface: K, A4, A6, A8
    3: (0.0, -8.83e-05, -5.035e-07, -7.798e-10),
    11: (0.0, -3.384e-05, -8.764e-07, 0.0),
    12: (0.0, 1.846e-04, -2.859e-06, 7.671e-08),
    16: (0.0, 1.359e-04, -4.273e-06, 0.0),
    17: (0.0, 3.742e-04, 4.655e-06, 0.0),
}  # fmt: skip


def rows(d7, d9, d17, d21):
    """Surfaces 1 to 21: radius, thickness, (index, Abbe number)."""
    return [
        (32.331, 1.5, (1.8042, 46.5)),  # 1
        (16.659, 0.2, (1.52972, 42.7)),
        (12.789, 0.852, None),
        (17.074, 1.3, (1.83481, 42.7)),
        (8.652, 3.959, None),  # 5
        (249.303, 1.3, (1.7725, 49.6)),
        (13.217, d7, None),
        (17.004, 2.612, (1.84666, 23.8)),
        (80.028, d9, None),
        (INF, 1.0, None),  # 10: stop
        (8.333, 4.719, (1.4971, 81.6)),
        (-430.837, 0.262, None),
        (18.58, 3.702, (1.497, 81.6)),
        (-14.042, 2.02, (1.834, 37.3)),
        (11.437, 0.365, None),  # 15
        (11.947, 2.694, (1.59891, 65.2)),
        (-20.235, d17, None),
        (INF, 0.5, (1.51633, 64.1)),
        (INF, 0.62, None),
        (INF, 0.5, (1.51633, 64.1)),  # 20
        (INF, d21, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US8824059B2/table-21")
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
