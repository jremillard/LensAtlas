"""US8873158B2/embodiment-1: zoom lens, 7 elements, 5.11 to 24.25 mm, f/2.88 to 6.09. Optiland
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

POSITIONS = {  # focal length, F-number, half field, d4, d12, d14
    1: (5.11, 2.88, 37.74, 15.76, 4.97, 3.0),
    2: (12.76, 4.88, 17.23, 4.17, 13.45, 3.0),
    3: (24.25, 6.09, 9.13, 0.5, 26.17, 2.99),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    1: (-38.7519, 1.00832e-05, 2.705e-06, -5.94864e-08, 2.56058e-10, 1.734e-12),
    2: (-1.39145, 3.56819e-04, 7.55304e-06, -1.4304e-07, 2.05905e-09, -4.52444e-11),
    5: (-0.227089, -3.07024e-04, -6.29064e-06, 2.04588e-07, -2.35144e-08, 0.0),
    10: (487.266, 4.43585e-04, 3.53534e-05, -7.59402e-06, 5.32148e-07, 0.0),
    11: (0.0, 0.0, 0.0, -6.73754e-06, 0.0, 0.0),
}  # fmt: skip


def rows(d4, d12, d14):
    """Surfaces 1 to 16: radius, thickness, (index, Abbe number)."""
    return [
        (-70.07, 1.0, (1.84954, 40.1)),  # 1
        (6.688, 1.91, None),
        (10.503, 1.53, (1.94595, 18)),
        (20.495, d4, None),
        (6.82, 1.6, (1.85135, 40.1)),  # 5
        (222.233, 0.2, None),
        (8.056, 1.25, (1.804, 46.6)),
        (44.556, 0.5, (1.80809, 22.8)),
        (3.925, 0.95, None),
        (317.377, 1.3, (1.76802, 49.2)),  # 10
        (-18.077, 0.5, None),
        (INF, d12, None),  # 12: stop
        (32.356, 1.5, (1.713, 53.9)),
        (-30.223, d14, None),
        (INF, 0.8, (1.51633, 64.1)),  # 15
        (INF, 0.41, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US8873158B2/embodiment-1")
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
    # From surface 14, the last one with power, with the plates as thickness / index.
    out[f"bf_{position}"] = paraxial_focus(lens) + (
        sum(t / (glass[0] if glass else 1) for _, t, glass in table[13:-1])
    )
    out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))
