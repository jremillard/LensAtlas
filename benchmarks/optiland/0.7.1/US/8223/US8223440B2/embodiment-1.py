"""US8223440B2/embodiment-1: zoom lens, 23 elements, 8.2 to 164 mm, f/1.8 to 2.73. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 25

POSITIONS = {  # focal length, F-number, half field, d12, d21, d24
    1: (8.2, 1.8, 33.85, 1.17, 55.34, 4.4),
    2: (16.4, 1.8, 18.54, 22.84, 30.57, 7.5),
    3: (33.29, 1.8, 9.38, 37.62, 13.32, 9.97),
    4: (109.33, 1.87, 2.88, 51.83, 2.39, 6.69),
    5: (164.0, 2.73, 1.92, 54.42, 4.78, 1.71),
}

ASPHERES = {  # surface: K, A3, A4, ... A12
    13: (8.5886, -4.50041e-07, 7.05382e-06, 1.66019e-08, -1.80303e-08, -8.87373e-10, 7.49637e-11, 1.9934e-11, -8.01854e-13, -1.17115e-13, 5.80206e-15),
}  # fmt: skip


def rows(d12, d21, d24):
    """Surfaces 1 to 45: radius, thickness, (index, Abbe number)."""
    return [
        (-332.526, 1.8, (1.902, 25.1)),  # 1
        (524.636, 5.84, None),
        (-272.645, 1.8, (1.72047, 34.7)),
        (119.34, 0.12, None),
        (119.387, 13.93, (1.43875, 95)),  # 5
        (-118.75, 8.04, None),
        (1839.222, 5.81, (1.43875, 95)),
        (-156.962, 0.15, None),
        (129.687, 8.48, (1.5924, 68.3)),
        (-369.251, 0.15, None),  # 10
        (62.991, 8.08, (1.7725, 49.6)),
        (163.572, d12, None),
        (228.519, 0.7, (1.883, 40.8)),
        (16.139, 5.93, None),
        (-162.36, 6.59, (1.80518, 25.4)),  # 15
        (-15.005, 0.7, (1.755, 52.3)),
        (27.315, 0.68, None),
        (22.172, 5.61, (1.60342, 38)),
        (-39.636, 0.88, None),
        (-24.853, 0.7, (1.83481, 42.7)),  # 20
        (-134.693, d21, None),
        (-28.312, 0.7, (1.7432, 49.3)),
        (46.74, 2.8, (1.84666, 23.8)),
        (-2634.956, d24, None),
        (INF, 1.3, None),  # 25: stop
        (363.155, 4.88, (1.65844, 50.9)),
        (-34.292, 0.15, None),
        (78.344, 3.2, (1.51823, 58.9)),
        (-1293.355, 0.15, None),
        (79.771, 7.0, (1.51633, 64.1)),  # 30
        (-31.873, 1.8, (1.834, 37.2)),
        (-345.747, 35.2, None),
        (52.089, 5.88, (1.48749, 70.2)),
        (-49.909, 1.67, None),
        (-88.953, 1.8, (1.83481, 42.7)),  # 35
        (28.616, 6.25, (1.51742, 52.4)),
        (-108.754, 3.17, None),
        (89.432, 6.93, (1.48749, 70.2)),
        (-29.788, 1.8, (1.834, 37.2)),
        (-123.485, 0.18, None),  # 40
        (53.971, 4.9, (1.51633, 64.1)),
        (-82.923, 4.5, None),
        (INF, 30.0, (1.60342, 38)),
        (INF, 16.2, (1.51633, 64.2)),
        (INF, 7.5, None),  # 45
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US8223440B2/embodiment-1")
    lens.surfaces.add(index=0, thickness=INF)
    for i, (radius, thickness, glass) in enumerate(table, start=1):
        extra = {}
        if i in ASPHERES:
            conic, *terms = ASPHERES[i]
            extra = {
                "surface_type": "odd_asphere",
                "conic": conic,
                "coefficients": [0.0, 0.0, *terms],  # starts with r^1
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
    # From surface 42, the last one with power, with the plates as thickness / index.
    out[f"bf_{position}"] = paraxial_focus(lens) + (
        sum(t / (glass[0] if glass else 1) for _, t, glass in table[41:-1])
    )
    out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))
