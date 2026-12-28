"""US8169714B2/example-4: zoom lens, 11 elements, 11.22 to 21.56 mm, f/4.08 to 5.77. Optiland
0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 9

POSITIONS = {  # focal length, F-number, half field, d6, d20
    1: (11.22, 4.08, 46.7, 19.666, 22.091),
    2: (21.56, 5.77, 26.95, 2.232, 36.962),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    1: (563.78, 5.709e-05, -3.634e-07, 1.208e-09, -1.767e-12, 0.0),
    2: (-0.435, -4.103e-05, 7.551e-08, -1.168e-08, 3.84e-11, -3.73e-13),
    4: (0.0, 8.548e-05, 3.413e-07, -1.992e-10, 4.11e-11, 0.0),
    19: (0.0, -7.166e-05, 3.633e-07, -2.984e-09, 2.245e-11, 0.0),
    20: (-0.779, -1.003e-05, -1.344e-07, 2.677e-09, -1.595e-11, 0.0),
}  # fmt: skip


def rows(d6, d20):
    """Surfaces 1 to 20: radius, thickness, (index, Abbe number)."""
    return [
        (338.104, 2.5, (1.8061, 40.92)),  # 1
        (9.461, 6.184, None),
        (-28.653, 1.9, (1.5831, 59.38)),
        (189.462, 1.0, None),
        (21.356, 3.192, (1.8052, 25.42)),  # 5
        (198.383, d6, None),
        (379.117, 1.94, (1.5532, 52.41)),
        (-37.974, 3.35, None),
        (INF, 1.0, None),  # 9: stop
        (15.17, 2.291, (1.7863, 41.57)),  # 10
        (378.434, 0.2, None),
        (147.91, 3.435, (1.4875, 70.23)),
        (-32.72, 0.9, (1.9037, 31.32)),
        (14.723, 5.985, (1.497, 81.54)),
        (-23.347, 0.2, None),  # 15
        (-204.418, 3.726, (1.6129, 37)),
        (-9.998, 1.1, (1.883, 40.76)),
        (20.819, 0.486, None),
        (19.506, 5.2, (1.5825, 59.32)),
        (-15.903, d20, None),  # 20
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US8169714B2/example-4")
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
