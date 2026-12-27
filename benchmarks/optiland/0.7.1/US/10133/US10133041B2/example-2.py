"""US10133041B2/example-2: zoom lens, 13 elements, 4.87 to 129.66 mm, f/1.24 to 4.56. Optiland
0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 15

POSITIONS = {  # focal length, F-number, half field, d7, d14, d22, d24
    1: (4.87, 1.24, 34.545, 0.7, 22.32, 10.25, 6.46),
    2: (23.98, 2.8, None, 15.44, 7.58, 2.9, 13.8),
    3: (129.66, 4.56, None, 21.97, 1.05, 14.79, 1.92),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    8: (0.0, 7.0431e-04, -3.10092e-05, 5.91121e-07, -4.04644e-09, 3.05772e-12, -1.72358e-13),
    9: (0.117, 7.15193e-04, -2.50281e-06, -7.87952e-07, -3.07315e-08, 9.07384e-10, 5.38614e-11),
    16: (-1.302, 7.16092e-06, 9.06954e-08, 4.09711e-10, -9.74176e-12, 6.87749e-14, 0.0),
    17: (-1.583, 6.06033e-05, -1.13303e-07, 4.56807e-10, -2.77046e-12, 2.55367e-14, 0.0),
    23: (0.416, -1.35326e-04, -1.30733e-06, 1.91945e-08, -8.36914e-10, 6.31021e-12, 0.0),
    24: (0.509, 6.89041e-05, 1.52253e-07, -1.42276e-08, -1.8173e-10, 4.72764e-12, 0.0),
}  # fmt: skip


def rows(d7, d14, d22, d24):
    """Surfaces 1 to 26: radius, thickness, (index, Abbe number)."""
    return [
        (71.478, 1.4, (1.85478, 24.8)),  # 1
        (36.372, 7.24, (1.55032, 75.5)),
        (-672.762, 0.15, None),
        (38.653, 3.99, (1.497, 81.61)),
        (135.531, 0.15, None),  # 5
        (23.714, 4.06, (1.59282, 68.63)),
        (64.535, d7, None),
        (-269.601, 0.8, (1.85135, 40.1)),
        (5.963, 2.92, None),
        (-11.581, 0.5, (1.883, 40.76)),  # 10
        (31.642, 0.1, None),
        (15.697, 2.0, (1.95906, 17.47)),
        (-29.294, 0.6, (1.883, 40.76)),
        (INF, d14, None),
        (INF, 0.7, None),  # 15: stop
        (14.929, 5.67, (1.8061, 40.88)),
        (-44.292, 0.47, None),
        (33.819, 0.8, (2.001, 29.13)),
        (10.681, 7.39, (1.497, 81.61)),
        (-19.333, 0.5, None),  # 20
        (INF, 0.6, (2.001, 29.13)),
        (19.611, d22, None),
        (11.171, 5.9, (1.497, 81.61)),
        (-19.776, d24, None),
        (INF, 2.1, (1.51633, 64.14)),  # 25
        (INF, 2.0, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US10133041B2/example-2")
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
