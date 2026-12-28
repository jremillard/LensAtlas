"""US8243370B2/example-1: zoom lens, 7 elements, 4.94 to 21.85 mm, f/2.06 to 5.1. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 5

POSITIONS = {  # focal length, F-number, half field, d4, d14, d16
    1: (4.94, 2.06, 38.18, 22.49, 4.17, 3.55),
    2: (13.39, 3.64, 19.07, 5.83, 15.56, 3.52),
    3: (21.85, 5.1, 11.96, 2.05, 26.96, 3.5),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (-754512000.0, -1.32965e-04, 2.62075e-06, -2.16164e-08, 5.85538e-11),
    2: (-2.06015, 5.83062e-04, -7.90703e-06, 2.14886e-07, -2.27615e-09),
    7: (-0.203607, -7.7629e-05, -1.74688e-07, -1.69755e-07, 2.201e-09),
    8: (990.155, -1.4713e-05, -3.47189e-06, 1.71944e-08, -8.31011e-09),
    15: (0.128502, -7.91998e-06, -1.79352e-07, 0.0, 0.0),
}  # fmt: skip


def rows(d4, d14, d16):
    """Surfaces 1 to 18: radius, thickness, (index, Abbe number)."""
    return [
        (34077.164, 1.4, (1.84954, 40.1)),  # 1
        (6.147, 2.37, None),
        (11.574, 2.3, (1.94595, 18)),
        (23.631, d4, None),
        (INF, 0.0, None),  # 5: stop
        (INF, 0.4, None),
        (8.527, 2.7, (1.6779, 55.3)),
        (142.944, 0.2, None),
        (7.193, 1.9, (1.51633, 64.1)),
        (22.221, 1.0, (1.80518, 25.4)),  # 10
        (4.997, 2.6, None),
        (11.645, 1.85, (1.51823, 58.9)),
        (-35.764, 0.35, None),
        (INF, d14, None),
        (17.304, 2.0, (1.58913, 61.3)),  # 15
        (75.747, d16, None),
        (INF, 1.0, (1.51633, 64.1)),
        (INF, 0.6, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US8243370B2/example-1")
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
