"""US8004772B2/table-29: zoom lens, 6 elements, 4.218 to 19.866 mm, f/2.92 to 6.16. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 11

POSITIONS = {  # focal length, F-number, half field, d4, d11, d13, d15
    1: (4.2182, 2.9181, 45.5442, 14.1856, 2.161, 3.7591, 0.898428),
    2: (10.9848, 4.94788, None, 3.9014, 11.4996, 1.6955, 0.857649),
    3: (19.8661, 6.15928, None, 0.2, 19.9321, 1.6476, 0.898928),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    1: (0.0, 3.04043e-06, 8.38044e-08, 3.68394e-10, 1.11988e-11, 0.0, 0.0),
    2: (-1.14246, 9.52084e-04, 1.16305e-05, -3.37781e-06, 2.84249e-07, -9.68993e-09, 1.17859e-10),
    3: (0.0, 2.77587e-04, 7.49692e-06, -2.20563e-06, 1.70898e-07, -5.50993e-09, 6.41238e-11),
    5: (-0.243504, -3.613e-04, 1.01452e-05, -3.95475e-06, 2.05823e-07, 0.0, 0.0),
    12: (0.0, -3.11808e-04, 1.60552e-05, -9.71795e-07, 2.22891e-07, -2.85194e-09, 0.0),
    13: (0.0, 3.67285e-05, -1.4833e-05, 2.12933e-06, 5.52463e-08, 2.05349e-09, 0.0),
}  # fmt: skip


def rows(d4, d11, d13, d15):
    """Surfaces 1 to 15: radius, thickness, (index, Abbe number)."""
    return [
        (59.05, 1.06, (1.8528, 39)),  # 1
        (5.462, 1.504, None),
        (8.606, 1.75, (1.99537, 20.7)),
        (14.381, d4, None),
        (4.367, 2.5, (1.80359, 40.8)),  # 5
        (-67.535, 0.0, None),
        (-67.535, 0.4, (1.80518, 25.5)),
        (3.801, 0.477, None),
        (12.232, 1.144, (1.7725, 49.6)),
        (-16.773, 0.3, None),  # 10
        (INF, d11, None),  # 11: stop
        (145.661, 1.334, (1.60602, 57.4)),
        (-11.92, d13, None),
        (INF, 0.78, (1.5168, 64.2)),
        (INF, d15, None),  # 15
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US8004772B2/table-29")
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
