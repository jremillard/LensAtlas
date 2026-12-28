"""US10095011B2/table-37: zoom lens, 18 elements, 16.48 to 48.5 mm, f/2.9. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 16

POSITIONS = {  # focal length, F-number, half field, d5, d15, d22, d32
    1: (16.48, 2.9, 42.0, 2.828, 20.819, 7.37, 37.500467),
    2: (28.36, 2.9, 26.8, 16.386, 8.414, 3.135, 51.89116),
    3: (48.5, 2.9, 16.3, 31.349, 1.1, 1.0, 69.888641),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    6: (0.0, 1.899e-05, -3.814e-08, 2.039e-10, -5.984e-13, 9.993e-16),
    18: (0.0, -2.121e-06, -2.383e-09, -9.869e-12, 4.086e-14, 0.0),
    27: (0.0, 2.609e-05, 8.252e-09, 4.088e-11, -7.864e-14, 0.0),
}  # fmt: skip


def rows(d5, d15, d22, d32):
    """Surfaces 1 to 32: radius, thickness, (index, Abbe number)."""
    return [
        (418.75, 1.5, (1.84666, 23.8)),  # 1
        (144.994, 4.61, (1.734, 51.5)),
        (502.019, 0.15, None),
        (58.067, 5.007, (1.741, 52.7)),
        (147.543, d5, None),  # 5
        (69.715, 0.3, (1.52972, 42.7)),
        (48.179, 1.2, (1.883, 40.8)),
        (15.372, 10.514, None),
        (-37.583, 1.0, (1.883, 40.8)),
        (54.399, 0.388, None),  # 10
        (40.915, 4.998, (1.65412, 39.7)),
        (-30.956, 1.994, None),
        (-19.018, 1.0, (1.72916, 54.7)),
        (105.592, 3.578, (1.84666, 23.8)),
        (-44.163, d15, None),  # 15
        (INF, 1.5, None),  # 16: stop
        (50.343, 5.005, (1.7725, 49.5)),
        (-75.246, 0.2, None),
        (35.796, 4.915, (1.43875, 95)),
        (-121.993, 2.507, None),  # 20
        (-34.785, 1.322, (1.83481, 42.7)),
        (87.172, d22, None),
        (36.075, 6.579, (1.497, 81.6)),
        (-41.808, 1.797, None),
        (1099.164, 3.0, (1.84666, 23.8)),  # 25
        (76.179, 0.5, (1.52972, 42.7)),
        (434.172, 2.161, None),
        (-65.959, 1.2, (1.90366, 31.3)),
        (85.855, 5.867, (1.497, 81.6)),
        (-37.279, 1.0, None),  # 30
        (-258.747, 3.869, (1.72, 43.7)),
        (-41.854, d32, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US10095011B2/table-37")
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
