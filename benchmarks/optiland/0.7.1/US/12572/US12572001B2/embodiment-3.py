"""US12572001B2/embodiment-3: zoom lens, 13 elements, 9.97 to 14.64 mm, f/3.5 to 4.23. Optiland
0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 12

POSITIONS = {  # focal length, F-number, half field, d9, d18, d20, d22, d24
    1: (9.97, 3.5, 49.63, 10.09, 1.44, 5.42, 0.99, 10.06),
    2: (12.66, 3.94, 44.83, 4.76, 2.18, 4.68, 3.0, 12.25),
    3: (14.64, 4.23, 41.54, 1.89, 2.76, 4.11, 4.0, 14.31),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    21: (0.0, -1.91538e-04, 5.07567e-06, -8.17417e-08, 5.32571e-10),
    22: (0.0, -6.30674e-05, 4.22634e-06, -5.18522e-08, 2.90202e-10),
}  # fmt: skip


def rows(d9, d18, d20, d22, d24):
    """Surfaces 1 to 24: radius, thickness, (index, Abbe number)."""
    return [
        (52.248, 2.62, (1.51633, 64.1)),  # 1
        (140.0, 0.15, None),
        (26.292, 0.8, (1.90043, 37.4)),
        (10.697, 3.2, None),
        (60.521, 0.8, (1.95375, 32.3)),  # 5
        (10.056, 3.71, None),
        (-25.717, 0.8, (1.497, 81.5)),
        (14.607, 4.06, (1.90366, 31.3)),
        (-55.225, d9, None),
        (-101.139, 2.2, (1.48749, 70.2)),  # 10
        (-21.879, 2.89, None),
        (INF, 1.75, None),  # 12: stop
        (13.538, 5.13, (1.48749, 70.2)),
        (-10.601, 1.0, (1.7725, 49.6)),
        (-22.35, 3.58, None),  # 15
        (20.04, 0.7, (1.90043, 37.4)),
        (8.853, 4.71, (1.497, 81.5)),
        (-21.1, d18, None),
        (-19.295, 0.7, (1.91082, 35.3)),
        (-100.891, d20, None),  # 20
        (-24.999, 1.5, (1.5311, 55.9)),
        (-26.775, d22, None),
        (-182.094, 4.42, (1.60311, 60.6)),
        (-22.0, d24, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US12572001B2/embodiment-3")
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
