"""US8599493B2/example-1: zoom lens, 14 elements, 3.4 to 33.99 mm, f/1.65 to 3. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 18

POSITIONS = {  # focal length, F-number, half field, d11, d17, d22, d27, d29
    1: (3.4, 1.65, 41.41, 0.8, 30.52, 6.07, 4.68, 0.49481),
    2: (16.51, 2.68, 10.3, 22.09, 9.24, 3.05, 7.7, 0.484616),
    3: (33.99, 3.0, 5.04, 28.81, 2.51, 5.13, 5.62, 0.495926),
}

ASPHERES = {  # surface: K, A3, A4, ... A9
    19: (-0.645262, 6.34587e-05, 0.0, 7.85935e-06, 0.0, 1.74595e-07, 0.0, -2.57266e-10),
    20: (0.0, 1.10048e-04, 0.0, 2.44525e-05, 0.0, -1.79303e-07, 0.0, 1.49523e-09),
}  # fmt: skip


def rows(d11, d17, d22, d27, d29):
    """Surfaces 1 to 29: radius, thickness, (index, Abbe number)."""
    return [
        (107.068, 2.2, (2.00069, 25.5)),  # 1
        (35.07, 8.46, None),
        (-1192.69, 4.7, (1.48749, 70.2)),
        (-80.519, 3.97, None),
        (-35.196, 2.0, (1.69895, 30.1)),  # 5
        (-4022.775, 5.26, (1.804, 46.6)),
        (-49.538, 0.2, None),
        (82.474, 5.12, (1.60311, 60.6)),
        (-81.176, 0.2, None),
        (32.774, 4.14, (1.6968, 55.5)),  # 10
        (155.749, d11, None),
        (35.78, 0.7, (1.83481, 42.7)),
        (7.479, 4.52, None),
        (-30.808, 0.7, (1.804, 46.6)),
        (21.273, 0.66, None),  # 15
        (15.903, 1.97, (1.95906, 17.5)),
        (76.029, d17, None),
        (INF, 0.7, None),  # 18: stop
        (9.4, 3.31, (1.6935, 53.2)),
        (1048.075, 2.17, None),  # 20
        (21.485, 0.7, (1.8061, 33.3)),
        (8.085, d22, None),
        (12.681, 2.13, (1.6968, 55.5)),
        (-34.677, 0.3, None),
        (30.396, 3.35, (1.60311, 60.6)),  # 25
        (-9.995, 0.7, (1.92286, 18.9)),
        (-464.076, d27, None),
        (INF, 4.2, (1.51633, 64.1)),
        (INF, d29, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US8599493B2/example-1")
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
    out[f"bf_{position}"] = paraxial_focus(lens)
    out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))
