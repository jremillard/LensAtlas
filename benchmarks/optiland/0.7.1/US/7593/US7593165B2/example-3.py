"""US7593165B2/example-3: zoom lens, 12 elements, 5.045 to 58.729 mm, f/2.85 to 3.7. Optiland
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
    1: (5.045, 2.85, 38.699, 0.5, 24.1396, 2.0285, 3.2122, 1.197723),
    2: (17.457, 3.652, None, 14.761, 8.6351, 4.111, 5.7721, 1.196375),
    3: (58.729, 3.702, None, 27.2426, 0.7477, 3.4779, 6.8279, 1.196317),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    19: (0.0, -4.435e-03, 3.6218e-04, -3.5765e-05, 1.7826e-06),
    20: (0.0, -7.2133e-03, 3.896e-04, -5.4771e-05, 1.1718e-06),
    21: (0.0, 8.4309e-04, 4.7699e-05, -1.6842e-06, 3.4713e-08),
    22: (0.0, 7.973e-04, 3.781e-05, -8.2557e-07, 3.7474e-08),
}  # fmt: skip


def rows(d5, d11, d18, d20, d24):
    """Surfaces 1 to 24: radius, thickness, (index, Abbe number)."""
    return [
        (50.772, 1.5, (1.84666, 23.78)),  # 1
        (28.374, 4.8, (1.48749, 70.45)),
        (496.259, 0.1, None),
        (27.555, 3.4, (1.7725, 49.65)),
        (81.579, d5, None),  # 5
        (62.848, 0.9, (1.883, 40.8)),
        (9.355, 4.4, None),
        (-28.218, 0.7, (1.713, 53.93)),
        (11.703, 1.41, None),
        (14.121, 2.3, (1.92286, 20.88)),  # 10
        (48.011, d11, None),
        (35.615, 1.4, (1.8042, 46.49)),
        (-36.208, 0.28, None),
        (INF, 0.87, None),  # 14: stop
        (10.535, 2.6, (1.59551, 39.23)),  # 15
        (-8.462, 2.8, (1.8061, 33.27)),
        (5.535, 2.7, (1.65844, 50.84)),
        (-11.674, d18, None),
        (7.1, 1.1, (1.607, 27.1)),
        (3.401, d20, None),  # 20
        (22.815, 3.4, (1.53048, 55.72)),
        (-11.634, 2.744, None),
        (INF, 1.1, (1.5168, 64.2)),
        (INF, d24, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US7593165B2/example-3")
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
