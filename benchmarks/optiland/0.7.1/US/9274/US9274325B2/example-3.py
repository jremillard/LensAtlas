"""US9274325B2/example-3: zoom lens, 17 elements, 56.6 to 195 mm, f/4.5 to 6.45. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 16

POSITIONS = {  # focal length, F-number, half field, d5, d10, d26, d29
    1: (56.6, 4.5, 13.57, 1.3, 15.76, 6.28, 22.0),
    2: (135.79, 5.85, 5.74, 27.24, 5.73, 13.51, 30.48),
    3: (195.0, 6.45, 4.01, 35.25, 0.8, 13.3, 37.98),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    17: (0.0, -7.52783e-05, 4.89909e-07, 7.8271e-09, 4.08741e-11, -1.18013e-12),
    18: (0.0, 4.5656e-05, 8.72676e-07, 1.22417e-08, 0.0, 0.0),
}  # fmt: skip


def rows(d5, d10, d26, d29):
    """Surfaces 1 to 31: radius, thickness, (index, Abbe number)."""
    return [
        (49.288, 2.72, (1.48749, 70.2)),  # 1
        (153.997, 0.2, None),
        (72.655, 1.5, (1.8061, 40.9)),
        (32.511, 5.24, (1.48749, 70.2)),
        (-217.332, d5, None),  # 5
        (-115.214, 0.9, (1.72, 50.2)),
        (16.623, 2.76, (1.84666, 23.9)),
        (41.956, 2.01, None),
        (-36.63, 0.9, (1.7725, 49.6)),
        (270.27, d10, None),  # 10
        (21.2, 3.7, (1.66672, 48.3)),
        (-138.048, 1.23, None),
        (15.576, 4.93, (1.497, 81.5)),
        (-78.185, 0.9, (1.84666, 23.9)),
        (27.137, 3.3, None),  # 15
        (INF, 2.7, None),  # 16: stop
        (98.001, 2.2, (1.58313, 59.4)),
        (5000.0, 3.5, None),
        (-72.058, 1.47, (1.8061, 33.3)),
        (-18.816, 0.6, (1.6935, 53.2)),  # 20
        (25.574, 3.0, None),
        (17.937, 2.73, (1.48749, 70.2)),
        (-33.932, 2.1, None),
        (205.789, 0.6, (1.6968, 55.5)),
        (11.034, 2.0, (1.54072, 47.2)),  # 25
        (29.745, d26, None),
        (-32.721, 3.35, (1.762, 40.1)),
        (-13.878, 1.0, (1.51633, 64.1)),
        (-119.227, d29, None),
        (INF, 1.7, (1.544, 60)),  # 30
        (INF, 1.41, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US9274325B2/example-3")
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
