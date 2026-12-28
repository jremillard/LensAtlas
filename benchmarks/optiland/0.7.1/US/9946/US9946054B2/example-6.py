"""US9946054B2/example-6: zoom lens, 16 elements, 3.48 to 348 mm, f/3.3 to 7.3. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 16

POSITIONS = {  # focal length, F-number, half field, d7, d15, d16, d23, d26, d29
    1: (3.48, 3.3, 40.61, 0.5, 43.22, 5.99, 2.54, 3.04, 8.65),
    2: (34.81, 5.9, 6.35, 52.11, 4.09, 5.63, 12.46, 11.35, 17.79),
    3: (348.0, 7.3, 0.64, 76.87, 0.62, 0.45, 20.8, 26.74, 1.56),
}

ASPHERES = {  # surface: K, A4, A6, A8
    17: (0.0, -7.62681e-05, -1.35038e-06, -7.47938e-09),
    18: (0.0, 3.66618e-05, -1.90867e-06, 4.01731e-09),
}  # fmt: skip


def rows(d7, d15, d16, d23, d26, d29):
    """Surfaces 1 to 31: radius, thickness, (index, Abbe number)."""
    return [
        (107.849, 1.45, (1.91082, 35.3)),  # 1
        (66.919, 4.6, (1.43875, 94.9)),
        (290.617, 0.05, None),
        (89.823, 4.3, (1.43875, 94.9)),
        (-971.001, 0.05, None),  # 5
        (58.981, 4.4, (1.43875, 94.9)),
        (181.843, d7, None),
        (8028.99, 0.69, (1.83481, 42.7)),
        (8.729, 4.2, None),
        (-38.448, 0.55, (1.804, 46.6)),  # 10
        (155.694, 1.7, None),
        (-16.734, 0.55, (1.83481, 42.7)),
        (-63.456, 0.05, None),
        (51.187, 1.71, (1.95906, 17.5)),
        (-43.656, d15, None),  # 15
        (INF, d16, None),  # 16: stop
        (10.653, 3.5, (1.55332, 71.7)),
        (-113.546, 1.98, None),
        (26.478, 0.5, (1.7725, 49.6)),
        (10.256, 0.44, None),  # 20
        (12.235, 0.5, (1.80518, 25.4)),
        (8.711, 3.65, (1.456, 90.3)),
        (-21.088, d23, None),
        (-109.906, 0.35, (1.7725, 49.6)),
        (8.692, 1.25, (1.6727, 32.1)),  # 25
        (40.178, d26, None),
        (21.785, 2.8, (1.7432, 49.3)),
        (-19.604, 0.46, (1.95906, 17.5)),
        (-41.971, d29, None),
        (INF, 1.0, (1.51633, 64.1)),  # 30
        (INF, 1.4, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US9946054B2/example-6")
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
    # From surface 29, the last one with power, with the plates as thickness / index.
    out[f"bf_{position}"] = paraxial_focus(lens) + (
        sum(t / (glass[0] if glass else 1) for _, t, glass in table[28:-1])
    )
    out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))
