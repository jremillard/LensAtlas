"""US8970967B2/example-7: zoom lens, 6 elements, 22.1 to 46.19 mm, f/3.6 to 5.6. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 8

POSITIONS = {  # focal length, F-number, half field, d5, d12
    1: (22.1, 3.6, 31.72, 18.95, 28.16),
    2: (34.22, 4.59, 21.76, 6.74, 36.68),
    3: (46.19, 5.6, 16.48, 0.97, 45.09),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (0.0, -2.43089e-05, -3.93339e-07, 3.2489e-09, -6.97561e-11),
    12: (0.0, 1.47371e-04, -1.81007e-06, 1.79631e-07, -3.43776e-09),
}  # fmt: skip


def rows(d5, d12):
    """Surfaces 1 to 12: radius, thickness, (index, Abbe number)."""
    return [
        (103.239, 1.05, (1.6968, 55.5)),  # 1
        (13.032, 0.1, (1.67271, 16.7)),
        (10.686, 3.1, None),
        (14.676, 2.1, (1.80809, 22.8)),
        (25.276, d5, None),  # 5
        (13.575, 2.4, (1.6968, 55.5)),
        (-66.124, 1.05, None),
        (INF, 1.05, None),  # 8: stop
        (-34.745, 1.2, (1.92286, 18.9)),
        (-10295.023, 4.8, None),  # 10
        (-49.447, 1.8, (1.59201, 67)),
        (-31.525, d12, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US8970967B2/example-7")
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
