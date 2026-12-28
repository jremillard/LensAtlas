"""US8625204B2/example-1: zoom lens, 8 elements, 5.12 to 39.01 mm, f/3.33 to 6.3. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 10

POSITIONS = {  # focal length, F-number, half field, d3, d9, d15, d17
    1: (5.12, 3.33, 33.04, 0.3, 19.2, 5.69, 4.37),
    2: (6.6, 3.57, 28.39, 1.68, 14.5, 5.35, 5.68),
    3: (39.01, 6.3, 5.67, 16.35, 0.97, 16.7, 6.93),
}

ASPHERES = {  # surface: K, A4, A6, A8
    5: (0.0, 2.11455e-05, 1.11207e-06, -4.97616e-08),
    11: (-1.01603, 7.1163e-04, -2.05335e-05, 1.06051e-06),
    12: (-1042.72, -1.51387e-04, 0.0, 0.0),
}  # fmt: skip


def rows(d3, d9, d15, d17):
    """Surfaces 1 to 19: radius, thickness, (index, Abbe number)."""
    return [
        (21.145, 0.5, (1.92286, 18.9)),  # 1
        (16.357, 2.1, (1.7725, 49.6)),
        (91.251, d3, None),
        (107.994, 0.3, (1.80604, 40.8)),
        (6.248, 3.11, None),  # 5
        (-24.577, 0.4, (1.7725, 49.6)),
        (37.208, 0.1, None),
        (12.545, 1.37, (1.95906, 17.5)),
        (38.533, d9, None),
        (INF, -0.4, None),  # 10: stop
        (4.438, 1.56, (1.58313, 59.4)),
        (-61.644, 0.2, None),
        (4.597, 0.4, (1.94595, 18)),
        (3.26, 1.4, None),
        (INF, d15, None),  # 15
        (17.989, 1.1, (1.51633, 64.1)),
        (-286.294, d17, None),
        (INF, 0.8, (1.51633, 64.1)),
        (INF, 0.97, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US8625204B2/example-1")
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
