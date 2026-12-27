"""US9465204B2/example-2: zoom lens, 8 elements, 14.24 to 41.18 mm, f/3.6 to 5.73. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 9

POSITIONS = {  # focal length, F-number, half field, d6, d12, d14
    1: (14.24, 3.599, 41.2, 17.597, 2.235, 7.839),
    2: (24.25, 4.422, None, 7.338, 5.33, 12.558),
    3: (41.18, 5.731, None, 0.5, 11.119, 15.909),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    5: (0.0, -8.1884e-05, -2.7042e-07, 1.4238e-08, -4.0588e-10),
    6: (0.0, -9.9349e-05, 4.2182e-07, -6.1084e-09, -2.2166e-10),
    7: (0.0, 4.2062e-05, -5.7246e-07, 7.1083e-08, -1.2063e-09),
    8: (0.0, 1.6242e-04, -1.7979e-06, 1.0048e-07, -2.0625e-09),
    12: (0.0, 3.4943e-05, 2.8257e-06, -7.7626e-08, 4.272e-09),
    13: (0.0, 5.114e-04, -3.3672e-05, 1.0216e-06, -1.381e-08),
    14: (0.0, 5.763e-04, -3.2837e-05, 8.6468e-07, -1.0733e-08),
    15: (0.0, -3.8824e-05, 7.4513e-07, -2.1479e-09, -1.0307e-11),
    16: (0.0, -2.5322e-05, 2.0336e-07, 3.7625e-09, -2.9594e-11),
}  # fmt: skip


def rows(d6, d12, d14):
    """Surfaces 1 to 16: radius, thickness, (index, Abbe number)."""
    return [
        (64.702, 0.8, (1.6968, 55.53)),  # 1
        (11.606, 3.422, None),
        (-88.327, 0.7, (1.497, 81.54)),
        (27.506, 0.2, None),
        (15.778, 1.914, (1.63493, 23.9)),  # 5
        (31.865, d6, None),
        (10.795, 2.116, (1.80139, 45.45)),
        (113.014, 0.849, None),
        (INF, 1.0, None),  # 9: stop
        (28.817, 0.4, (1.90366, 31.32)),  # 10
        (7.1, 3.5, (1.59201, 67.02)),
        (-24.966, d12, None),
        (-171.145, 0.6, (1.53071, 55.69)),
        (11.052, d14, None),
        (-97.09, 3.574, (1.76802, 49.24)),  # 15
        (-20.177, 14.438, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US9465204B2/example-2")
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
