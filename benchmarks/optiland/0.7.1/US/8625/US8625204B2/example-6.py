"""US8625204B2/example-6: zoom lens, 6 elements, 4.42 to 29.5 mm, f/3.22 to 7.29. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 7

POSITIONS = {  # focal length, F-number, half field, d2, d6, d12, d14
    1: (4.42, 3.22, 37.03, 0.6, 18.9, 2.83, 4.51),
    2: (8.82, 4.31, 23.72, 4.2, 8.35, 2.83, 8.29),
    3: (29.5, 7.29, 7.48, 23.01, 1.2, 6.35, 17.96),
}

ASPHERES = {  # surface: K, A4, A6, A8
    3: (25254.8, -1.2659e-04, 0.0, 0.0),
    4: (-0.641412, 6.67205e-05, 8.38319e-06, -2.12522e-07),
    5: (1.59032, -7.16273e-04, 0.0, 0.0),
    6: (-2.17489, -6.21677e-04, 4.26433e-06, 3.17809e-08),
    8: (-0.626431, 5.61436e-04, 4.66623e-05, 1.40195e-06),
    9: (-17.6634, 7.84352e-04, 0.0, 0.0),
    10: (-1.40066, -7.19348e-04, 0.0, 0.0),
    11: (-1.82931, 1.85429e-03, 1.18881e-04, 1.4933e-05),
}  # fmt: skip


def rows(d2, d6, d12, d14):
    """Surfaces 1 to 16: radius, thickness, (index, Abbe number)."""
    return [
        (45.655, 1.4, (1.48749, 70.2)),  # 1
        (-145.547, d2, None),
        (1126.705, 0.7, (1.76802, 49.2)),
        (4.678, 2.3, None),
        (9.872, 1.5, (2.00178, 19.3)),  # 5
        (15.269, d6, None),
        (INF, -0.5, None),  # 7: stop
        (4.34, 1.8, (1.55332, 71.7)),
        (-23.688, 1.0, None),
        (9.308, 0.5, (2.00178, 19.3)),  # 10
        (4.843, 0.6, None),
        (INF, d12, None),
        (89.566, 0.6, (1.84666, 23.9)),
        (-27.475, d14, None),
        (INF, 0.8, (1.51633, 64.1)),  # 15
        (INF, 2.34, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US8625204B2/example-6")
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
