"""US10310240B2/data-1: zoom lens, 12 elements, 3.86 to 30.73 mm, f/1.63 to 4. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 10

POSITIONS = {  # focal length, F-number, half field, d2, d9, d19, d21
    1: (3.86, 1.63, 61.2, 0.6, 48.61, 1.78, 2.46),
    2: (14.53, 2.51, 16.7, 26.32, 10.48, 4.7, 11.94),
    3: (30.73, 4.0, 8.04, 16.38, 1.8, 7.19, 28.07),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    11: (-0.321252, -2.43022e-05, -4.09554e-08, -6.57816e-10, -4.37261e-12),
    12: (0.0, 3.40354e-05, -3.53503e-08, -9.53608e-10, 0.0),
    17: (1.10167, -2.56689e-06, 5.35569e-08, -7.34329e-10, 7.10741e-12),
    20: (-52013.5, -1.16004e-04, 3.94426e-06, -3.02893e-07, 7.32199e-09),
    21: (0.0, 7.34718e-05, -2.89091e-06, 0.0, 0.0),
}  # fmt: skip


def rows(d2, d9, d19, d21):
    """Surfaces 1 to 25: radius, thickness, (index, Abbe number)."""
    return [
        (52.038, 2.26, (1.6968, 55.5)),  # 1
        (69.603, d2, None),
        (47.67, 1.3, (1.91082, 35.3)),
        (13.09, 7.61, None),
        (466.02, 0.95, (1.83481, 42.7)),  # 5
        (52.881, 3.19, None),
        (-34.709, 0.8, (1.59522, 67.7)),
        (26.743, 2.62, (1.95906, 17.5)),
        (124.179, d9, None),
        (INF, 1.0, None),  # 10: stop
        (12.28, 3.9, (1.55332, 71.7)),
        (-124.025, 4.16, None),
        (22.367, 0.5, (1.8061, 33.3)),
        (11.899, 1.17, None),
        (16.875, 0.5, (2.00069, 25.5)),  # 15
        (11.773, 4.78, (1.4971, 81.6)),
        (-24.562, 0.45, None),
        (10.407, 2.5, (1.59522, 67.7)),
        (27.247, d19, None),
        (-437.946, 0.5, (1.58313, 59.4)),  # 20
        (7.84, d21, None),
        (39.802, 1.89, (1.59522, 67.7)),
        (-20.199, 4.01, None),
        (INF, 1.99, (1.51633, 64.1)),
        (INF, 0.5, None),  # 25
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US10310240B2/data-1")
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
    # From surface 23, the last one with power, with the plates as thickness / index.
    out[f"bf_{position}"] = paraxial_focus(lens) + (
        sum(t / (glass[0] if glass else 1) for _, t, glass in table[22:-1])
    )
    out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))
