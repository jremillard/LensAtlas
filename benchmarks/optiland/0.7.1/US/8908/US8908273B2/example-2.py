"""US8908273B2/example-2: zoom lens, 18 elements, 16.48 to 33.95 mm, f/2.88. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 15

POSITIONS = {  # focal length, F-number, half field, d9, d12, d14, d22, d31
    1: (16.48, 2.884, 54.0, 27.37, 4.87, 3.17, 12.5, 38.505148),
    2: (24.0, 2.884, None, 11.19, 5.37, 6.9, 5.81, 48.857929),
    3: (33.95, 2.884, None, 1.59, 5.72, 9.74, 0.3, 64.042401),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    1: (0.0, -4.296e-06, 3.898e-09, -2.279e-12, -3.793e-15, 4.018e-18),
    2: (-0.795, 7.276e-06, -6.558e-09, 9.77e-11, 0.0, 0.0),
    7: (-24.978, 9.573e-06, -2.997e-08, 3.432e-11, 0.0, 0.0),
    18: (3.325, -3.108e-06, -3.879e-09, -1.171e-11, 3.651e-14, 0.0),
    31: (3.972, 1.066e-05, 9.92e-09, -5.022e-12, 1.113e-13, 4.038e-18),
}  # fmt: skip


def rows(d9, d12, d14, d22, d31):
    """Surfaces 1 to 31: radius, thickness, (index, Abbe number)."""
    return [
        (50.943, 3.0, (1.7669, 46.85)),  # 1
        (14.571, 12.74, None),
        (-116.435, 1.55, (1.883, 40.76)),
        (155.379, 2.28, None),
        (-103.837, 1.5, (1.60972, 53.12)),  # 5
        (71.864, 0.2, (1.55389, 38.09)),
        (64.903, 1.0, None),
        (61.824, 5.28, (1.69694, 28.43)),
        (-82.7, d9, None),
        (57.224, 1.05, (1.84666, 23.78)),  # 10
        (25.769, 5.16, (1.61699, 43.08)),
        (-104.954, d12, None),
        (45.674, 4.89, (1.55319, 49.96)),
        (-82.7, d14, None),
        (INF, 1.54, None),  # 15: stop
        (-137.172, 2.14, (1.84666, 23.78)),
        (-44.7, 1.0, (1.87656, 36.33)),
        (46.002, 4.67, None),
        (-27.961, 0.8, (1.883, 40.76)),
        (-90.721, 0.15, None),  # 20
        (124.583, 4.3, (1.84666, 23.78)),
        (-50.211, d22, None),
        (31.982, 8.14, (1.49782, 82.51)),
        (-36.308, 1.1, (1.85275, 41.53)),
        (459.166, 0.05, None),  # 25
        (52.795, 5.92, (1.49782, 82.51)),
        (-53.353, 0.15, None),
        (48.593, 1.1, (1.883, 40.76)),
        (20.995, 11.59, (1.49782, 82.51)),
        (-41.053, 1.6, (1.883, 40.76)),  # 30
        (-97.91, d31, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US8908273B2/example-2")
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
