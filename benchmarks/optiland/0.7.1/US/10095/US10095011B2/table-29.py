"""US10095011B2/table-29: zoom lens, 19 elements, 16.48 to 48.5 mm, f/2.9. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 16

POSITIONS = {  # focal length, F-number, half field, d5, d15, d23, d33
    1: (16.48, 2.9, 42.0, 2.828, 21.488, 7.37, 37.498346),
    2: (28.36, 2.9, 26.8, 16.504, 8.564, 3.033, 51.626862),
    3: (48.5, 2.9, 16.3, 32.371, 1.105, 1.0, 68.048991),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    6: (0.0, 1.8e-05, -3.412e-08, 1.565e-10, -4.087e-13, 6.846e-16),
    19: (0.0, -2.34e-06, -2.348e-09, -5.884e-12, 3.209e-14, 0.0),
    28: (0.0, 2.559e-05, 7.103e-09, 2.085e-11, -5.084e-14, 0.0),
}  # fmt: skip


def rows(d5, d15, d23, d33):
    """Surfaces 1 to 33: radius, thickness, (index, Abbe number)."""
    return [
        (406.592, 1.5, (1.84666, 23.8)),  # 1
        (125.6, 4.839, (1.7725, 49.6)),
        (577.584, 0.15, None),
        (58.397, 5.426, (1.7725, 49.6)),
        (138.431, d5, None),  # 5
        (75.516, 0.3, (1.52972, 42.7)),
        (50.739, 1.2, (1.883, 40.8)),
        (15.466, 9.894, None),
        (-39.061, 1.0, (1.883, 40.8)),
        (57.538, 0.794, None),  # 10
        (41.03, 5.144, (1.59551, 39.2)),
        (-28.936, 1.745, None),
        (-19.244, 1.0, (1.72916, 54.7)),
        (138.052, 3.298, (1.84666, 23.8)),
        (-43.608, d15, None),  # 15
        (INF, 1.5, None),  # 16: stop
        (56.072, 1.2, (1.84666, 23.8)),
        (46.332, 3.933, (1.83481, 42.7)),
        (-89.117, 0.2, None),
        (36.853, 5.882, (1.497, 81.6)),  # 20
        (-137.734, 2.87, None),
        (-35.579, 2.376, (1.883, 40.8)),
        (94.485, d23, None),
        (38.073, 6.298, (1.497, 81.6)),
        (-40.292, 1.357, None),  # 25
        (-5283.593, 2.0, (1.84666, 23.8)),
        (83.842, 0.5, (1.52972, 42.7)),
        (2085.744, 1.997, None),
        (-63.997, 1.0, (1.90366, 31.3)),
        (80.442, 6.004, (1.497, 81.6)),  # 30
        (-37.536, 1.0, None),
        (-262.987, 5.983, (1.72, 43.7)),
        (-39.548, d33, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US10095011B2/table-29")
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
