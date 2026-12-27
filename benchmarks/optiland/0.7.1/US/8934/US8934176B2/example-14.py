"""US8934176B2/example-14: zoom lens, 11 elements, 10.3 to 29.1 mm, f/3.64 to 5.86. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 12

POSITIONS = {  # focal length, F-number, half field, d6, d15, d20
    1: (10.3, 3.64, 39.39, 17.8651, 3.7597, 15.476009),
    2: (18.75, 4.23, None, 5.8489, 2.164, 25.276313),
    3: (29.1, 5.86, None, 1.0, 1.55, 36.779204),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    2: (-0.1972, -2.1183e-06, -2.6605e-09, 1.1966e-09, -3.0855e-11),
    13: (-8.4148, 2.7745e-05, -2.0384e-06, -2.7176e-07, -9.6003e-09),
    17: (-0.7017, 1.588e-04, 1.8851e-06, -5.0971e-08, 8.8426e-10),
}  # fmt: skip


def rows(d6, d15, d20):
    """Surfaces 1 to 20: radius, thickness, (index, Abbe number)."""
    return [
        (25.0, 1.8, (1.7433, 49.32)),  # 1
        (8.5722, 5.23, None),
        (-31.9974, 0.8, (1.497, 81.54)),
        (25.7099, 0.15, None),
        (16.2678, 2.16, (1.84666, 23.78)),  # 5
        (33.0579, d6, None),
        (27.356, 0.8, (1.79504, 28.69)),
        (12.7778, 2.62, (1.603, 65.44)),
        (-27.784, 3.04, None),
        (10.6214, 2.34, (1.603, 65.44)),  # 10
        (28.5797, 1.86, None),
        (INF, 1.1, None),  # 12: stop
        (-27.4165, 1.37, (1.82115, 24.06)),
        (-17.0648, 0.8, (1.755, 52.32)),
        (21.3149, d15, None),  # 15
        (18.9858, 2.05, (1.6779, 54.89)),
        (-30.446, 0.15, None),
        (155.5536, 0.8, (1.85026, 32.35)),
        (12.8042, 2.38, (1.603, 65.44)),
        (-74.184, d20, None),  # 20
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US8934176B2/example-14")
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
