"""US7277235B2/example-3: zoom lens, 16 elements, 18.5 to 131 mm, f/3.8 to 5.9. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 15

POSITIONS = {  # focal length, F-number, d5, d14, d20, d29
    1: (18.5, 3.8, 2.46, 16.35, 14.93, 41.240261),
    2: (70.0, 3.8, 33.89, 6.4, 4.79, 64.702296),
    3: (131.0, 5.9, 43.65, 2.9, 1.1, 77.484965),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    6: (-1.0, 9.5637e-06, -4.9393e-09, -6.7442e-11, 2.9938e-13),
    27: (-1.0, -2.4233e-05, -1.883e-08, -9.2533e-11, 0.0),
}  # fmt: skip


def rows(d5, d14, d20, d29):
    """Surfaces 1 to 29: radius, thickness, (index, Abbe number)."""
    return [
        (164.0905, 1.5, (1.84666, 23.78)),  # 1
        (67.6857, 8.0837, (1.618, 63.38)),
        (-613.2094, 0.1, None),
        (53.0522, 5.5, (1.7725, 49.61)),
        (131.246, d5, None),  # 5
        (107.6967, 0.2, (1.55389, 38.09)),
        (100.6081, 1.0, (1.804, 46.58)),
        (14.2885, 5.9799, None),
        (-37.4985, 0.9, (1.7725, 49.61)),
        (60.0005, 0.0044, None),  # 10
        (28.8752, 4.3, (1.84666, 23.78)),
        (-33.0419, 0.3511, None),
        (-26.434, 0.9, (1.8061, 40.94)),
        (73.0574, d14, None),
        (INF, 0.5, None),  # 15: stop
        (31.8505, 1.0, (1.7859, 44.2)),
        (21.683, 2.8, (1.53172, 48.87)),
        (-45.9949, 1.9509, None),
        (-22.0786, 0.9, (1.804, 46.58)),
        (-40.6412, d20, None),  # 20
        (29.5499, 5.0004, (1.51633, 64.14)),
        (-95.1249, 3.2225, None),
        (54.885, 5.0, (1.497, 81.61)),
        (-36.1062, 0.1776, None),
        (-43.1181, 2.3853, (1.84666, 23.78)),  # 25
        (267.3975, 3.8599, None),
        (241.5414, 0.2, (1.55389, 38.09)),
        (241.5414, 5.0, (1.58144, 40.75)),
        (-64.6981, d29, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd):
    lens = Optic("US7277235B2/example-3")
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
    lens.wavelengths.add(WAVELENGTH, is_primary=True)
    return lens


def paraxial_focus(lens):
    """Distance from the last surface of the table, for light parallel to the axis."""
    y, u = lens.paraxial.marginal_ray()
    return -value(y[-2]) / value(u[-2])


out = {}
for position, (focal, f_number, *spaces) in POSITIONS.items():
    table = rows(*spaces)
    lens = build(table, focal / f_number)
    out[f"f_{position}"] = value(lens.paraxial.f2())
    out[f"bf_{position}"] = paraxial_focus(lens)
print(json.dumps(out))
