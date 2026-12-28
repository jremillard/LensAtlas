"""US12360349B2/example-2: zoom lens, 14 elements, 9.28 to 17.46 mm, f/4.12. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 11

POSITIONS = {  # focal length, F-number, half field, d10, d16, d22, d24
    1: (9.28, 4.12, 63.97, 20.04, 3.45, 3.11, 13.0),
    2: (13.27, 4.12, 56.44, 8.07, 2.91, 3.72, 17.96),
    3: (17.46, 4.12, 51.1, 1.47, 2.24, 4.37, 23.0),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    1: (0.0, 3.68563e-06, 1.13383e-08, -5.34353e-11, 9.9213e-14, -9.28575e-17, 3.46574e-20),
    2: (-2.88595, 4.69727e-05, -2.52131e-08, 5.96275e-11, -4.24223e-13, 4.44692e-16, 2.58187e-20),
    23: (0.0, -5.67278e-05, 1.43835e-07, -3.07928e-09, 9.76724e-12, 1.90744e-14, 0.0),
}  # fmt: skip


def rows(d10, d16, d22, d24):
    """Surfaces 1 to 24: radius, thickness, (index, Abbe number)."""
    return [
        (47.256, 2.2, (1.72916, 54.7)),  # 1
        (17.118, 2.79, None),
        (24.198, 1.4, (2.001, 29.1)),
        (15.482, 9.78, None),
        (93.291, 1.3, (1.72916, 54.7)),  # 5
        (17.451, 5.47, None),
        (-89.287, 1.3, (1.497, 81.5)),
        (25.838, 0.2, None),
        (22.822, 5.58, (1.738, 32.3)),
        (-84.298, d10, None),  # 10
        (INF, 1.24, None),  # 11: stop
        (16.172, 1.0, (1.98612, 16.5)),
        (11.597, 5.85, (1.51742, 52.4)),
        (-16.472, 1.0, (1.90043, 37.4)),
        (16.494, 3.89, (1.8081, 22.8)),  # 15
        (-32.381, d16, None),
        (15.972, 1.2, (2.0509, 26.9)),
        (12.131, 8.38, (1.497, 81.5)),
        (-36.138, 0.15, None),
        (20.739, 1.2, (1.95375, 32.3)),  # 20
        (10.634, 11.55, (1.43875, 94.7)),
        (51.02, d22, None),
        (-42.509, 1.5, (2.00069, 25.5)),
        (-81.533, d24, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US12360349B2/example-2")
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
