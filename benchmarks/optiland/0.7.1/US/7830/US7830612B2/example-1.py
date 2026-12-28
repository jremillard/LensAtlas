"""US7830612B2/example-1: zoom lens, 11 elements, 4.34 to 42.42 mm, f/3.1 to 5.77. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 14

POSITIONS = {  # focal length, F-number, half field, d5, d11, d18, d20, d22
    1: (4.34, 3.1, 41.6, 0.46, 13.63, 1.53, 2.29, 4.08),
    2: (13.47, 4.38, 15.95, 12.62, 5.23, 2.77, 7.64, 2.82),
    3: (42.42, 5.77, 5.19, 24.1, 0.85, 3.01, 12.97, 2.03),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    12: (-1.53973, -1.70567e-04, 2.06757e-05, -1.75786e-06, 8.45932e-09),
    13: (-3.81666, 1.77528e-04, 2.11832e-05, -1.19231e-06, 1.78553e-08),
    19: (0.895045, -7.28776e-05, 8.74312e-06, -2.04432e-07, 3.51374e-09),
    20: (0.370279, 2.87976e-04, -2.79339e-05, 5.99582e-06, -3.97598e-07),
}  # fmt: skip


def rows(d5, d11, d18, d20, d22):
    """Surfaces 1 to 24: radius, thickness, (index, Abbe number)."""
    return [
        (46.387, 0.91, (1.84666, 23.9)),  # 1
        (29.238, 3.92, (1.48749, 70.2)),
        (-274.226, 0.63, None),
        (33.397, 2.47, (1.713, 53.9)),
        (107.612, d5, None),  # 5
        (102.207, 1.07, (1.883, 40.8)),
        (5.722, 2.8, None),
        (-22.53, 0.89, (1.7725, 49.6)),
        (17.499, 0.08, None),
        (10.741, 2.69, (1.92286, 18.9)),  # 10
        (72.161, d11, None),
        (15.035, 0.99, (1.58313, 59.4)),
        (-13.224, 1.28, None),
        (INF, 2.03, None),  # 14: stop
        (71.351, 1.49, (1.92286, 18.9)),  # 15
        (9.857, 0.17, None),
        (10.414, 1.63, (1.7725, 49.6)),
        (-9.896, d18, None),
        (32.734, 1.04, (1.6935, 53.2)),
        (5.68, d20, None),  # 20
        (-610.102, 1.6, (1.883, 40.8)),
        (-11.363, d22, None),
        (INF, 0.8, (1.51633, 64.1)),
        (INF, 0.59, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US7830612B2/example-1")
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
    # From surface 22, the last one with power, with the plates as thickness / index.
    out[f"bf_{position}"] = paraxial_focus(lens) + (
        sum(t / (glass[0] if glass else 1) for _, t, glass in table[21:-1])
    )
    out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))
