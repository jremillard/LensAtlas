"""US12222478B2/example-4: zoom lens, 12 elements, 14.42 to 29.1 mm, f/4.07. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 14

POSITIONS = {  # focal length, F-number, half field, d8, d14, d19, d21, d23
    1: (14.42, 4.073, 57.894, 33.229, 2.125, 2.0, 8.5, 14.998309),
    2: (20.0, 4.072, None, 16.105, 2.115, 2.982, 5.069, 23.092549),
    3: (29.1, 4.066, None, 1.5, 2.279, 4.774, 3.922, 30.399423),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    2: (-1.0, -9.16e-07, 3e-08, -1.16e-10, 1.53e-13, 0.0),
    4: (-1.0, 3.15e-05, -2.15e-08, 4.46e-10, -1.1e-12, 2.22e-15),
    17: (0.0, 5.91e-05, 1.04e-07, 3.02e-09, -4.09e-11, 0.0),
    23: (0.0, 3.06e-05, 2.73e-08, -4.72e-11, 7.08e-13, 0.0),
}  # fmt: skip


def rows(d8, d14, d19, d21, d23):
    """Surfaces 1 to 23: radius, thickness, (index, Abbe number)."""
    return [
        (92.6299, 3.0, (1.68348, 54.8)),  # 1
        (15.6707, 4.579, None),
        (28.3714, 2.9, (1.68348, 54.8)),
        (21.1217, 12.704, None),
        (-37.5549, 1.9, (1.68348, 54.8)),  # 5
        (88.7538, 0.1, None),
        (98.4709, 5.412, (1.86109, 34.82)),
        (-53.5809, d8, None),
        (20.4942, 4.232, (1.59349, 67)),
        (164.2419, 3.859, None),  # 10
        (16.6996, 1.2, (1.883, 40.66)),
        (8.6895, 4.536, (1.52748, 56)),
        (180.5156, 2.5, None),
        (INF, d14, None),  # 14: stop
        (-357.3526, 1.1, (1.816, 46.59)),  # 15
        (14.5973, 3.507, (1.49782, 82.57)),
        (-561.4574, 1.192, None),
        (36.9758, 6.029, (1.49782, 82.57)),
        (-12.8551, d19, None),
        (-20.0563, 1.0, (1.55199, 62.6)),  # 20
        (48.7452, d21, None),
        (-64.1291, 1.2, (1.5168, 63.88)),
        (-53.1851, d23, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US12222478B2/example-4")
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
