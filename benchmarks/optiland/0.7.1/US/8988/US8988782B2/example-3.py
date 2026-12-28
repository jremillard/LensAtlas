"""US8988782B2/example-3: zoom lens, 8 elements, 3.69 to 19.5 mm, f/2.88 to 6.06. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 13

POSITIONS = {  # focal length, F-number, half field, d4, d13, d15, d17
    1: (3.69, 2.88, 41.81, 16.75, 1.08, 1.86, 3.58),
    2: (11.58, 4.47, 18.5, 2.73, 8.55, 3.22, 4.13),
    3: (19.5, 6.06, 11.24, 1.14, 8.85, 13.34, 3.1),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (1829.17, -1.74088e-04, 2.8607e-06, -3.25948e-08, 1.94661e-10),
    2: (-1.72657, 8.86009e-04, -1.6838e-05, 2.55783e-07, -2.13899e-09),
    6: (-0.26002, -1.95054e-04, -1.11712e-05, 3.00629e-06, -2.40089e-07),
    7: (-1143.75, 4.08192e-04, -4.09463e-06, 2.16565e-06, -2.42695e-07),
    12: (-0.277497, -1.06955e-04, -1.56331e-05, 2.86732e-07, 1.4509e-07),
    15: (1.58372, -2.52075e-04, 8.16426e-06, -1.5482e-06, 6.99933e-08),
    17: (2.47041, 4.39509e-04, -1.64707e-05, 6.58136e-07, -1.05048e-08),
}  # fmt: skip


def rows(d4, d13, d15, d17):
    """Surfaces 1 to 19: radius, thickness, (index, Abbe number)."""
    return [
        (-349.186, 0.7, (1.85135, 40.1)),  # 1
        (4.61, 2.2, None),
        (9.94, 1.65, (2.00272, 19.3)),
        (22.506, d4, None),
        (INF, -0.3, None),  # 5
        (6.052, 1.32, (1.83441, 37.3)),
        (-459.909, 0.2, None),
        (8.648, 1.1, (1.497, 81.5)),
        (26.607, 0.4, (1.92286, 20.9)),
        (4.759, 1.23, None),  # 10
        (-50.367, 1.0, (1.55332, 71.7)),
        (-6.834, 0.5, None),
        (INF, d13, None),  # 13: stop
        (22.181, 0.7, (1.55332, 71.7)),
        (10.223, d15, None),  # 15
        (22.546, 1.58, (1.58313, 59.4)),
        (-16.9, d17, None),
        (INF, 0.8, (1.51633, 64.1)),
        (INF, 0.37, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US8988782B2/example-3")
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
    # From surface 17, the last one with power, with the plates as thickness / index.
    out[f"bf_{position}"] = paraxial_focus(lens) + (
        sum(t / (glass[0] if glass else 1) for _, t, glass in table[16:-1])
    )
    out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))
