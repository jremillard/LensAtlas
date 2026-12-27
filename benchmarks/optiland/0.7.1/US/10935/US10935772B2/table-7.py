"""US10935772B2/table-7: zoom lens, 11 elements, 18.538 to 53.339 mm, f/3.6 to 5.77. Optiland
0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 12  # not given in the patent

POSITIONS = {  # focal length, F-number, half field, d6, d12, d15, d20
    1: (18.538, 3.605, 38.587, 43.626, 2.45, 6.788, 35.683),
    2: (28.896, 4.55, None, 20.912, 4.207, 8.311, 43.942),
    3: (53.339, 5.767, None, 1.273, 10.084, 7.45, 55.891),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    2: (-0.864, 9.368e-06, 2.0539e-09, 4.6218e-11, 7.4937e-15),
    7: (0.0, -1.1011e-05, 5.5255e-08, -2.4435e-09, 0.0),
    8: (0.0, 2.2843e-05, 7.6512e-08, -2.528e-09, 0.0),
}  # fmt: skip


def rows(d6, d12, d15, d20):
    """Surfaces 1 to 22: radius, thickness, (index, Abbe number)."""
    return [
        (664.2203, 2.0, (1.59201, 67.02)),  # 1
        (12.4206, 9.063, None),
        (99.0474, 1.7, (1.834, 37.34)),
        (44.9342, 0.382, None),
        (27.4552, 4.648, (1.76182, 26.61)),  # 5
        (82.1402, d6, None),
        (27.5225, 4.248, (1.61881, 63.85)),
        (341.9552, 3.733, None),
        (41.6779, 1.0, (1.84666, 23.78)),
        (17.589, 4.766, (1.5168, 64.2)),  # 10
        (-20.4065, 1.0, None),
        (INF, d12, None),  # 12: stop
        (-43.889, 2.597, (1.84666, 23.78)),
        (-13.2199, 1.0, (1.8042, 46.5)),
        (29.7835, d15, None),  # 15
        (-217.0738, 2.391, (1.497, 81.61)),
        (-18.3135, 0.3, None),
        (63.0476, 2.475, (1.497, 81.61)),
        (-21.336, 1.0, (1.83481, 42.72)),
        (-161.5834, d20, None),  # 20
        (INF, 2.0, (1.5168, 64.2)),
        (INF, 1.0, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US10935772B2/table-7")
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
    if angle:
        out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))
