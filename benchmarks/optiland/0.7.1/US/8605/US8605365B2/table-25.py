"""US8605365B2/table-25: zoom lens, 8 elements, 2.69 to 9 mm, f/1.34 to 2.74. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 8

POSITIONS = {  # focal length, F-number, half field, d7, d8, d17
    1: (2.69, 1.34, 65.6, 10.837, 10.618, 5.700692),
    2: (9.0, 2.74, 19.0, 1.433, 0.8, 15.518529),
}

ASPHERES = {  # surface: K, A4, A6, A8
    11: (0.0, -2.312e-04, -1.24e-06, -2.45e-08),
    12: (0.0, 2.924e-04, -2.15e-06, 2.17e-08),
}  # fmt: skip


def rows(d7, d8, d17):
    """Surfaces 1 to 17: radius, thickness, (index, Abbe number)."""
    return [
        (25.064, 1.0, (1.834, 37.2)),  # 1
        (9.763, 3.89, None),
        (16.614, 0.9, (1.72916, 54.7)),
        (6.818, 4.82, None),
        (-16.256, 0.8, (1.497, 81.6)),  # 5
        (10.447, 2.73, (1.80518, 25.4)),
        (78.0, d7, None),
        (INF, d8, None),  # 8: stop
        (8.873, 2.0, (1.48749, 70.2)),
        (12.947, 0.1, None),  # 10
        (8.788, 4.62, (1.58913, 61.2)),
        (-34.459, 0.1, None),
        (23.44, 0.89, (1.80518, 25.4)),
        (5.285, 4.75, (1.51742, 52.4)),
        (-18.414, 1.0, None),  # 15
        (INF, 2.0, (1.51633, 64.1)),
        (INF, d17, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US8605365B2/table-25")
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
