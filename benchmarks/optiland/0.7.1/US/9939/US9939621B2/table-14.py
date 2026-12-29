"""US9939621B2/table-14: zoom lens, 9 elements, 10.2 to 29.4 mm, f/3.6 to 6.35. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 11

POSITIONS = {  # focal length, F-number, half field, d6, d14, d16, d18
    1: (10.2, 3.6, 38.8, 18.13, 2.12, 5.41, 12.89042),
    2: (18.6, None, None, 6.61, 7.29, 8.01, 12.943472),
    3: (29.4, 6.35, 15.6, 1.45, 13.58, 11.16, 12.815716),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (0.0, 1.232e-04, -1.192e-06, 9.574e-09, -1.191e-11),
    4: (0.0, -9.802e-06, -1.437e-06, -1.507e-08, -7.874e-11),
    9: (0.0, 2.704e-05, 3.771e-06, -1.175e-07, 0.0),
    15: (0.0, 4.69e-04, 3.43e-05, -9.148e-07, 0.0),
    16: (0.0, 6.793e-04, 3.487e-05, -8.133e-07, 0.0),
    18: (0.0, 5.62e-05, -1.305e-06, 4.685e-09, 7.83e-12),
}  # fmt: skip


def rows(d6, d14, d16, d18):
    """Surfaces 1 to 18: radius, thickness, (index, Abbe number)."""
    return [
        (78.892, 0.8, (1.745, 52.4)),  # 1
        (10.034, 1.71, None),
        (17.452, 1.0, (1.8512, 40)),
        (9.307, 0.98, None),
        (12.455, 2.27, (2.0007, 25.5)),  # 5
        (26.745, d6, None),
        (15.912, 1.59, (1.638, 61)),
        (-36.986, 1.13, None),
        (-14.015, 0.8, (1.4978, 82.6)),
        (-36.732, 1.15, None),  # 10
        (INF, 0.9, None),  # 11: stop
        (13.073, 0.8, (1.6133, 35.8)),
        (5.489, 2.81, (1.4978, 82.6)),
        (-33.124, d14, None),
        (-32.118, 0.8, (1.5452, 63.7)),  # 15
        (43.926, d16, None),
        (-77.198, 2.73, (1.6263, 60.3)),
        (-16.492, d18, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US9939621B2/table-14")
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
    lens = build(table, focal / (f_number or 4), angle or 0.0)
    out[f"f_{position}"] = value(lens.paraxial.f2())
    out[f"bf_{position}"] = paraxial_focus(lens)
    if angle:
        out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))
