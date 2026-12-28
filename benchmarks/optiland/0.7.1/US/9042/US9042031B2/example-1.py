"""US9042031B2/example-1: zoom lens, 12 elements, 5 to 69.97 mm, f/3.5 to 5.74. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 16

POSITIONS = {  # focal length, F-number, half field, d5, d11, d13, d21, d24, d28
    1: (5.0, 3.5, 34.29, 0.8, 7.42, 18.5, 10.75, 5.94, 0.50476),
    2: (25.18, 5.07, 8.75, 13.48, 1.79, 3.2, 16.37, 15.62, 0.501648),
    3: (69.97, 5.74, 3.17, 20.8, 0.8, 0.5, 29.64, 5.05, 0.48806),
}

ASPHERES = {  # surface: K, A4, A6, A8
    6: (-474.765, 2.18876e-05, 0.0, 0.0),
    7: (0.0215394, -6.54389e-05, 0.0, 0.0),
    14: (-1.47175, 1.0378e-04, 7.69273e-07, 1.06577e-08),
    15: (178907.0, 2.60764e-05, 0.0, 0.0),
}  # fmt: skip


def rows(d5, d11, d13, d21, d24, d28):
    """Surfaces 1 to 28: radius, thickness, (index, Abbe number)."""
    return [
        (37.537, 1.1, (1.84666, 23.8)),  # 1
        (22.47, 4.0, (1.497, 81.5)),
        (228.496, 0.1, None),
        (25.888, 2.4, (1.7725, 49.6)),
        (124.99, d5, None),  # 5
        (-435.582, 1.05, (1.85135, 40.1)),
        (6.547, 3.81, None),
        (-14.224, 0.6, (1.883, 40.8)),
        (49.116, 0.1, None),
        (22.089, 1.5, (2.10205, 16.8)),  # 10
        (-79.831, d11, None),
        (INF, 8.5, (1.834, 37.2)),
        (INF, d13, None),
        (9.864, 2.3, (1.55332, 71.7)),
        (1571.669, 1.0, None),  # 15
        (INF, 1.0, None),  # 16: stop
        (12.036, 0.6, (1.84666, 23.8)),
        (8.538, 1.71, None),
        (49.26, 2.1, (1.48749, 70.2)),
        (-9.072, 0.6, (1.883, 40.8)),  # 20
        (-14.067, d21, None),
        (16.357, 1.45, (1.48749, 70.2)),
        (-227.6, 0.7, (1.84666, 23.8)),
        (101.004, d24, None),
        (INF, 0.3, (1.51633, 64.1)),  # 25
        (INF, 1.6, None),
        (INF, 0.5, (1.51633, 64.1)),
        (INF, d28, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US9042031B2/example-1")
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
