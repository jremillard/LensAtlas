"""US11156811B2/example-5: zoom lens, 21 elements, 28 to 220 mm, f/4.12 to 6.49. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 13

POSITIONS = {  # focal length, F-number, half field, d5, d12, d21, d24, d29, d32, d35
    1: (28.0, 4.12, 34.16, 1.09, 23.9, 3.36, 11.36, 7.3, 8.43, 11.2),
    2: (70.0, 5.4, 17.18, 27.25, 12.01, 3.25, 5.48, 5.43, 13.83, 28.85),
    3: (220.0, 6.49, 5.62, 63.65, 2.84, 1.0, 1.0, 1.5, 25.68, 39.65),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    25: (0.0, -2.52096e-06, 5.38839e-08, 6.58401e-11, -8.44353e-14, 4.00412e-15),
    26: (0.0, 2.22129e-05, 5.42206e-08, 1.23891e-10, -3.37779e-13, 5.84579e-15),
}  # fmt: skip


def rows(d5, d12, d21, d24, d29, d32, d35):
    """Surfaces 1 to 35: radius, thickness, (index, Abbe number)."""
    return [
        (106.913, 2.0, (1.90366, 31.3)),  # 1
        (70.021, 6.89, (1.497, 81.5)),
        (575.047, 0.15, None),
        (70.651, 6.6, (1.497, 81.5)),
        (843.74, d5, None),  # 5
        (8705.783, 1.5, (1.8515, 40.8)),
        (26.703, 4.09, None),
        (-100.451, 1.4, (1.53775, 74.7)),
        (29.309, 3.67, (1.89286, 20.4)),
        (582.228, 1.45, None),  # 10
        (-52.899, 1.2, (1.83481, 42.7)),
        (236.369, d12, None),
        (INF, 0.4, None),  # 13: stop
        (37.292, 3.13, (1.58144, 40.8)),
        (-91.96, 0.2, None),  # 15
        (29.474, 4.52, (1.60342, 38)),
        (-74.475, 1.0, (1.95375, 32.3)),
        (36.941, 1.17, None),
        (43.325, 1.0, (2.001, 29.1)),
        (22.233, 3.81, (1.717, 47.9)),  # 20
        (-84.57, d21, None),
        (-25.413, 3.04, (1.9165, 31.6)),
        (-14.05, 1.0, (1.801, 35)),
        (-103.258, d24, None),
        (47.545, 4.96, (1.58313, 59.4)),  # 25
        (-40.36, 1.21, None),
        (250.856, 1.5, (1.85478, 24.8)),
        (55.271, 9.97, (1.43875, 94.7)),
        (-25.459, d29, None),
        (280.001, 3.49, (2.00069, 25.5)),  # 30
        (-44.623, 1.35, (1.8919, 37.1)),
        (35.472, d32, None),
        (-27.708, 1.5, (1.9165, 31.6)),
        (200.098, 6.32, (1.89286, 20.4)),
        (-44.441, d35, None),  # 35
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US11156811B2/example-5")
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
