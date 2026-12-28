"""US8498057B2/embodiment-6: zoom lens, 6 elements, 4.7 to 22.7 mm, f/3.6 to 6. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 5

POSITIONS = {  # focal length, F-number, half field, d4, d10, d12, d16
    1: (4.7, 3.6, 42.5, 16.472, 2.895, 3.626, 0.589897),
    2: (10.3, 5.4, 21.9, 6.028, 10.375, 2.506, 0.590128),
    3: (22.7, 6.0, 10.2, 0.61, 23.184, 1.8, 0.596275),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (0.0, -1.84e-04, 2.586e-06, 1.919e-07, -5.208e-09),
    4: (0.0, -4.095e-04, -3.67e-06, 4.065e-07, -1.229e-08),
    9: (2.09, -1.583e-03, -9.607e-05, -8.475e-07, -2.494e-07),
    10: (-0.11, 7.766e-04, 6.135e-05, -1.587e-05, 1.434e-06),
    11: (0.0, 4.522e-04, -3.21e-05, 2.814e-06, -7.709e-08),
    12: (0.0, 9.701e-04, -5.396e-05, 3.894e-06, -9.832e-08),
}  # fmt: skip


def rows(d4, d10, d12, d16):
    """Surfaces 1 to 16: radius, thickness, (index, Abbe number)."""
    return [
        (-147.609, 0.7, (1.72916, 54.7)),  # 1
        (6.732, 1.692, None),
        (12.535, 1.93, (1.6355, 23.9)),
        (37.051, d4, None),
        (INF, 0.65, None),  # 5: stop
        (6.035, 2.28, (1.883, 40.8)),
        (-19.954, 0.74, (2.00272, 19.3)),
        (64.149, 0.299, None),
        (7.382, 1.0, (1.6355, 23.9)),
        (4.015, d10, None),  # 10
        (146.897, 1.83, (1.54358, 55.7)),
        (-10.149, d12, None),
        (INF, 0.3, (1.5168, 64.2)),
        (INF, 0.56, None),
        (INF, 0.5, (1.5168, 64.2)),  # 15
        (INF, d16, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US8498057B2/embodiment-6")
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
