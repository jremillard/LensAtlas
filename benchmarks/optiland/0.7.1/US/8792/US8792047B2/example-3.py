"""US8792047B2/example-3: zoom lens, 13 elements, 5.17 to 97.78 mm, f/2.83 to 5.48. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 14

POSITIONS = {  # focal length, F-number, half field, d5, d13, d14, d24, d26
    1: (5.17, 2.83, 36.83, 0.7, 25.54, 7.5, 4.49, 8.16),
    2: (27.25, 3.89, 8.09, 27.64, 5.38, 2.43, 2.96, 17.52),
    3: (97.78, 5.48, 2.27, 40.81, 1.17, 0.75, 24.85, 10.54),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    4: (-0.00176307, -9.93865e-08, -2.90526e-11, -3.84237e-15, -2.28856e-15),
    15: (-0.44224, -8.40186e-05, 4.16653e-07, -7.35921e-08, 2.12069e-09),
    16: (-0.000000628357, 4.33153e-07, 5.61637e-08, -6.1498e-11, -4.01133e-13),
}  # fmt: skip


def rows(d5, d13, d14, d24, d26):
    """Surfaces 1 to 28: radius, thickness, (index, Abbe number)."""
    return [
        (74.172, 1.8, (2.185, 16)),  # 1
        (56.84, 6.25, (1.51633, 64.1)),
        (-854.616, 0.2, None),
        (39.494, 4.1, (1.6968, 55.5)),
        (102.106, d5, None),  # 5
        (51.319, 1.0, (1.883, 40.8)),
        (10.805, 2.1, None),
        (28.962, 0.8, (1.883, 40.8)),
        (9.187, 3.6, None),
        (-28.257, 0.7, (1.8061, 33.3)),  # 10
        (68.889, 0.2, None),
        (19.863, 2.4, (1.92286, 18.9)),
        (-111.789, d13, None),
        (INF, d14, None),  # 14: stop
        (9.711, 3.2, (1.58313, 59.4)),  # 15
        (-43.324, 2.68, None),
        (37.856, 0.7, (1.8061, 33.3)),
        (9.469, 0.5, None),
        (16.758, 0.7, (2.00069, 25.5)),
        (8.484, 2.7, (1.72, 50.2)),  # 20
        (-38.034, 0.31, None),
        (128.109, 0.7, (1.6968, 55.5)),
        (34.694, 0.3, None),
        (INF, d24, None),
        (19.526, 1.8, (1.58313, 59.4)),  # 25
        (-693.28, d26, None),
        (INF, 1.1, (1.51633, 64.1)),
        (INF, 1.15, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US8792047B2/example-3")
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
    # From surface 26, the last one with power, with the plates as thickness / index.
    out[f"bf_{position}"] = paraxial_focus(lens) + (
        sum(t / (glass[0] if glass else 1) for _, t, glass in table[25:-1])
    )
    out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))
