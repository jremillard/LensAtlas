"""US7593164B2/example-1: zoom lens, 12 elements, 5.045 to 58.728 mm, f/2.85 to 3.68. Optiland
0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 14

POSITIONS = {  # focal length, F-number, half field, d5, d11, d18, d20, d24
    1: (5.045, 2.85, 38.683, 0.5, 24.0588, 2.0, 3.1204, 1.201183),
    2: (17.457, 3.624, None, 13.996, 8.9834, 4.2191, 5.4992, 1.202121),
    3: (58.728, 3.678, None, 25.3371, 0.7873, 3.9155, 6.1972, 1.202908),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    19: (0.0, -2.8022e-03, 1.2536e-04, -5.1902e-06, 8.6442e-08),
    20: (0.0, -4.9351e-03, 1.0523e-04, -1.3011e-05, -6.0193e-07),
    21: (0.0, 8.334e-04, 3.9663e-05, -1.4564e-06, 2.988e-08),
    22: (0.0, 8.3422e-04, 2.926e-05, -5.7893e-07, 2.9784e-08),
}  # fmt: skip


def rows(d5, d11, d18, d20, d24):
    """Surfaces 1 to 24: radius, thickness, (index, Abbe number)."""
    return [
        (48.134, 1.5, (1.84666, 23.78)),  # 1
        (27.178, 5.4, (1.48749, 70.45)),
        (395.693, 0.1, None),
        (27.076, 3.6, (1.7725, 49.65)),
        (87.156, d5, None),  # 5
        (63.747, 0.9, (1.883, 40.8)),
        (9.313, 4.3, None),
        (-30.028, 0.7, (1.72916, 54.66)),
        (10.717, 1.28, None),
        (13.037, 2.4, (1.92286, 20.88)),  # 10
        (41.109, d11, None),
        (38.386, 1.6, (1.8042, 46.49)),
        (-33.376, 0.25, None),
        (INF, 0.87, None),  # 14: stop
        (10.497, 2.6, (1.59551, 39.23)),  # 15
        (-8.918, 2.0, (1.8061, 33.27)),
        (5.46, 3.9, (1.65844, 50.84)),
        (-11.89, d18, None),
        (8.445, 1.4, (1.607, 27.1)),
        (3.591, d20, None),  # 20
        (16.747, 3.7, (1.53048, 55.72)),
        (-13.01, 2.488, None),
        (INF, 1.1, (1.5168, 64.2)),
        (INF, d24, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US7593164B2/example-1")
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
    out[f"bf_{position}"] = paraxial_focus(lens)
    if angle:
        out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))
