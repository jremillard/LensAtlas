"""US8203799B2/example-7: zoom lens, 8 elements, 5.98 to 17.3 mm, f/3.07 to 5.97. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 8

POSITIONS = {  # focal length, F-number, half field, d4, d10, d12
    1: (5.98015, 3.0714, 36.2, 7.95358, 0.50682, 6.0118),
    2: (10.17008, 4.0188, 20.4, 2.65507, 4.63038, 5.49708),
    3: (17.29991, 5.97, 12.3, 0.3972, 13.39461, 1.50202),
}

ASPHERES = {  # surface: K, A4, A6, A8
    1: (0.0, -3.2514e-05, 3.6095e-06, 0.0),
    2: (0.0, -4.3475e-04, 1.5498e-05, 0.0),
    4: (0.0, -1.1455e-03, 4.2262e-05, 0.0),
    5: (-2.6186, 1.5819e-02, -1.5794e-03, 9.3004e-05),
    7: (0.0, -1.4635e-02, -1.2864e-03, -1.585e-03),
    13: (0.0, -5.9435e-03, 3.3217e-04, -9.3556e-06),
}  # fmt: skip


def rows(d4, d10, d12):
    """Surfaces 1 to 16: radius, thickness, (index, Abbe number)."""
    return [
        (-18.9513, 0.8, (1.53071, 55.69)),  # 1
        (9.972, 0.7, (1.7629, 15.8)),
        (20.3506, 0.8, (1.53071, 55.69)),
        (9.2279, d4, None),
        (2.4445, 1.2, (1.7432, 49.34)),  # 5
        (3.4222, 0.15, (1.7629, 15.8)),
        (1.8664, 0.6, None),
        (INF, 0.2, None),  # 8: stop
        (6.3242, 1.0, (2.0033, 28.27)),
        (-141.9999, d10, None),  # 10
        (-8.2165, 1.2, (1.7432, 49.34)),
        (-5.8953, d12, None),
        (-8.436, 0.6, (1.53071, 55.69)),
        (-6.6299, 0.3, None),
        (INF, 0.5, (1.51633, 64.14)),  # 15
        (INF, 0.47867, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US8203799B2/example-7")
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
    out[f"bf_{position}"] = paraxial_focus(lens)
    out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))
