"""US9874733B2/embodiment-1: zoom lens, 7 elements, 18.61 to 53.35 mm, f/3.63 to 6.48. Optiland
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

POSITIONS = {  # focal length, F-number, half field, d6, d15
    1: (18.61, 3.63, 36.28, 33.31, 35.24),
    2: (36.0, 5.05, 20.78, 10.45, 52.12),
    3: (53.35, 6.48, 14.36, 2.5, 68.96),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    3: (0.0, 5.2395e-06, 6.32236e-07, -5.7171e-09, 2.51753e-11, -4.89546e-14),
    4: (0.320136, -1.21364e-04, 2.009e-06, -2.69475e-08, 1.63123e-10, -4.99117e-13),
    5: (0.0, -1.56604e-04, 2.36856e-06, -3.1793e-08, 2.19801e-10, -6.01293e-13),
    6: (0.0, -1.10814e-04, 1.91068e-06, -2.6546e-08, 1.92591e-10, -5.25703e-13),
    7: (0.0, -2.76786e-05, -5.41984e-07, 8.50727e-09, -1.98067e-11, -1.61398e-12),
    8: (0.0, 6.95307e-05, -1.01381e-06, 3.09429e-08, -4.95095e-10, 2.02946e-12),
}  # fmt: skip


def rows(d6, d15):
    """Surfaces 1 to 15: radius, thickness, (index, Abbe number)."""
    return [
        (42.0, 1.3, (1.62299, 58.2)),  # 1
        (13.475, 6.8, None),
        (31.714, 2.0, (1.52996, 55.8)),
        (15.099, 4.23, None),
        (15.704, 2.7, (1.607, 27)),  # 5
        (24.593, d6, None),
        (14.322, 3.42, (1.52996, 55.8)),
        (-48.566, 1.0, None),
        (INF, 1.0, None),  # 9: stop
        (35.544, 2.15, (1.62299, 58.2)),  # 10
        (-51.641, 0.15, None),
        (-828.623, 1.0, (1.90366, 31.3)),
        (13.977, 4.03, None),
        (-25.058, 1.28, (1.62299, 58.2)),
        (-15.04, d15, None),  # 15
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US9874733B2/embodiment-1")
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
