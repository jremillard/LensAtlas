"""US8432617B2/example-12: zoom lens, 17 elements, 4.68 to 92.9 mm, f/2.67 to 3.95. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 15

POSITIONS = {  # focal length, F-number, half field, d6, d14, d23, d27
    1: (4.68, 2.67, 38.73, 1.0, 26.21, 1.27, 5.85),
    2: (19.29, 3.73, None, 18.66, 10.26, 5.94, 13.22),
    3: (92.9, 3.95, None, 34.27, 2.3, 8.37, 13.81),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    14: (0.0, -9.19823e-05, -8.80923e-07, 4.39702e-08, -1.24247e-09, 0.0),
    16: (0.0, -8.77784e-05, -1.01116e-06, 5.6418e-08, -2.23368e-09, 3.59187e-11),
    22: (0.0, -2.17277e-04, 5.36299e-06, -5.28517e-07, 1.1033e-08, -1.3725e-10),
    23: (0.0, -1.09771e-04, 5.91402e-06, -5.0913e-07, 8.38419e-09, -4.36735e-11),
    28: (0.0, 8.15873e-04, 4.82675e-06, -2.20386e-06, 4.1051e-08, 0.0),
    29: (0.0, 1.26016e-03, 1.60282e-05, -3.90922e-06, 7.56282e-08, 0.0),
}  # fmt: skip


def rows(d6, d14, d23, d27):
    """Surfaces 1 to 31: radius, thickness, (index, Abbe number)."""
    return [
        (51.0, 2.82, (1.92286, 18.9)),  # 1
        (31.584, 1.39, (1.69952, 16.99)),
        (37.866, 6.13, (1.48563, 85.2)),
        (-590.327, 0.1, None),
        (32.508, 3.44, (1.63246, 63.76)),  # 5
        (92.463, d6, None),
        (107.902, 1.1, (1.883, 40.76)),
        (7.686, 4.79, None),
        (-46.254, 0.8, (1.883, 40.76)),
        (12.396, 0.01, (1.514, 42.83)),  # 10
        (12.396, 4.87, (1.78472, 25.68)),
        (-12.684, 1.15, None),
        (-11.499, 0.8, (1.7725, 49.6)),
        (-320.898, d14, None),
        (INF, 1.3, None),  # 15: stop
        (10.743, 4.93, (1.58913, 61.14)),
        (-78.051, 0.1, None),
        (28.041, 2.77, (1.84666, 23.78)),
        (10.632, 1.42, None),
        (14.23, 3.12, (1.497, 81.54)),  # 20
        (-36.985, 0.64, None),
        (70.067, 1.36, (1.53071, 55.69)),
        (34.607, d23, None),
        (19.13, 2.68, (1.497, 81.54)),
        (-119.09, 0.01, (1.514, 42.83)),  # 25
        (-119.09, 0.82, (1.804, 46.57)),
        (76.031, d27, None),
        (147.374, 1.63, (1.53071, 55.69)),
        (-67.939, 1.09, None),
        (INF, 4.0, (1.5168, 64.2)),  # 30
        (INF, 0.97, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US8432617B2/example-12")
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
    # From surface 29, the last one with power, with the plates as thickness / index.
    out[f"bf_{position}"] = paraxial_focus(lens) + (
        sum(t / (glass[0] if glass else 1) for _, t, glass in table[28:-1])
    )
    if angle:
        out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))
