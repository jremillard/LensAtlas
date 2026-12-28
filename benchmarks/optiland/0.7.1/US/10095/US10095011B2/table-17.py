"""US10095011B2/table-17: zoom lens, 19 elements, 16.48 to 48.5 mm, f/2.9. Optiland 0.7.1.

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
    1: (16.48, 2.9, 42.0, 2.931, 21.82, 7.37, 37.500137),
    2: (28.36, 2.9, 26.8, 16.289, 8.716, 3.172, 51.166483),
    3: (48.5, 2.9, 16.3, 32.202, 1.178, 1.132, 66.989856),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    6: (0.0, 1.81e-05, -3.74e-08, 1.881e-10, -5.421e-13, 8.606e-16),
    19: (0.0, -2.784e-06, 9.257e-11, -1.393e-11, 7.134e-14, 0.0),
    28: (0.0, 2.817e-05, 5.01e-09, 5.942e-11, -1.443e-13, 0.0),
}  # fmt: skip


def rows(d5, d15, d23, d33):
    """Surfaces 1 to 33: radius, thickness, (index, Abbe number)."""
    return [
        (371.451, 1.5, (1.84666, 23.8)),  # 1
        (124.307, 5.041, (1.7725, 49.6)),
        (427.574, 0.15, None),
        (58.075, 5.575, (1.7725, 49.6)),
        (143.096, d5, None),  # 5
        (77.634, 0.3, (1.52972, 42.7)),
        (52.381, 1.2, (1.883, 40.8)),
        (15.605, 10.4, None),
        (-39.419, 1.0, (1.883, 40.8)),
        (53.009, 0.514, None),  # 10
        (40.187, 5.038, (1.65412, 39.7)),
        (-30.468, 1.658, None),
        (-19.612, 1.0, (1.72916, 54.7)),
        (124.288, 3.221, (1.84666, 23.8)),
        (-45.338, d15, None),  # 15
        (INF, 1.5, None),  # 16: stop
        (50.915, 1.289, (1.84666, 23.8)),
        (42.429, 4.275, (1.83481, 42.7)),
        (-67.601, 0.2, None),
        (39.622, 3.524, (1.497, 81.6)),  # 20
        (423.705, 3.069, None),
        (-35.056, 1.2, (1.883, 40.8)),
        (106.997, d23, None),
        (33.962, 7.381, (1.497, 81.6)),
        (-41.041, 1.0, None),  # 25
        (-4518.851, 2.5, (1.84666, 23.8)),
        (78.977, 0.5, (1.52972, 42.7)),
        (335.441, 2.247, None),
        (-63.564, 1.0, (1.90366, 31.3)),
        (81.792, 5.9, (1.497, 81.6)),  # 30
        (-35.394, 1.0, None),
        (-255.429, 5.753, (1.744, 44.8)),
        (-40.624, d33, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US10095011B2/table-17")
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
