"""US9651762B2/embodiment-2: zoom lens, 15 elements, 9.76 to 170.79 mm, f/2.88 to 3.9. Optiland
0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 16

POSITIONS = {  # focal length, F-number, half field, d7, d15, d16, d22, d25
    1: (9.76, 2.88, 36.48, 0.84, 57.87, 31.05, 1.49, 2.0),
    2: (100.07, 3.77, 4.68, 47.97, 10.75, 10.58, 7.77, 16.19),
    3: (170.79, 3.9, 2.75, 55.01, 3.7, 10.37, 11.94, 12.23),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    17: (-4.44096, 4.94109e-05, -1.63714e-07, 5.5929e-10, -1.3399e-12, 1.01262e-16),
    18: (0.0, 2.45721e-06, 7.6787e-09, -9.71622e-11, 0.0, 0.0),
    23: (0.392497, -6.7271e-06, -9.73779e-09, 1.29738e-11, -6.26947e-14, 0.0),
}  # fmt: skip


def rows(d7, d15, d16, d22, d25):
    """Surfaces 1 to 31: radius, thickness, (index, Abbe number)."""
    return [
        (248.37, 2.5, (1.8061, 33.3)),  # 1
        (77.675, 10.28, (1.497, 81.5)),
        (-698.008, 0.17, None),
        (91.618, 6.01, (1.497, 81.5)),
        (537.755, 0.17, None),  # 5
        (67.91, 6.71, (1.59522, 67.7)),
        (334.797, d7, None),
        (289.89, 1.6, (1.95375, 32.3)),
        (21.335, 6.84, None),
        (-49.095, 1.0, (1.76385, 48.5)),  # 10
        (60.883, 0.3, None),
        (37.288, 3.58, (1.95906, 17.5)),
        (-194.245, 2.22, None),
        (-31.321, 1.0, (1.497, 81.5)),
        (92.054, d15, None),  # 15
        (INF, d16, None),  # 16: stop
        (20.928, 6.64, (1.55332, 71.7)),
        (-104.991, 7.51, None),
        (54.978, 0.8, (1.8061, 33.3)),
        (18.179, 3.5, None),  # 20
        (37.606, 3.0, (1.497, 81.5)),
        (155.488, d22, None),
        (25.68, 6.27, (1.55332, 71.7)),
        (-30.406, 0.8, (1.8061, 33.3)),
        (-58.389, d25, None),  # 25
        (249.113, 0.8, (1.497, 81.5)),
        (20.12, 24.19, None),
        (19.958, 3.22, (1.497, 81.5)),
        (147.512, 3.0, None),
        (INF, 3.5, (1.51633, 64.1)),  # 30
        (INF, 2.02, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US9651762B2/embodiment-2")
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
