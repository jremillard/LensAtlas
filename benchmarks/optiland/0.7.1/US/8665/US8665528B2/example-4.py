"""US8665528B2/example-4: zoom lens, 6 elements, 3.78 to 19.4 mm, f/2.88 to 6.08. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 10

POSITIONS = {  # focal length, F-number, half field, d4, d10, d12, d14
    1: (3.78, 2.88, 42.09, 13.1, 3.95, 3.09, 0.776477),
    2: (11.59, 5.14, 18.48, 2.48, 13.99, 3.1, 0.798871),
    3: (19.4, 6.08, 11.3, 0.42, 24.03, 3.12, 0.809294),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    1: (17.9697, 4.65889e-05, -8.87048e-07, 1.54431e-08, -9.71293e-10, 5.50899e-12, 0.0),
    2: (-0.921491, 6.51932e-04, 4.5925e-06, 2.94972e-07, 1.1417e-08, -7.75143e-10, 6.97497e-13),
    5: (-0.659728, 2.15749e-04, -1.96571e-05, -8.66399e-07, 0.0, 3.51503e-09, 0.0),
    8: (-9.11569, -1.84052e-03, 2.67416e-04, -1.87259e-05, 0.0, 0.0, 0.0),
    9: (4.02986, -6.15745e-04, 2.13941e-04, -2.15824e-05, -1.1925e-08, 0.0, 0.0),
    11: (-138.433, 5.53869e-04, -5.26681e-05, 3.16059e-06, 0.0, -9.8169e-10, 0.0),
    12: (14.4537, 7.69116e-04, -3.03137e-05, 2.5815e-06, 0.0, 9.35952e-10, 0.0),
}  # fmt: skip


def rows(d4, d10, d12, d14):
    """Surfaces 1 to 14: radius, thickness, (index, Abbe number)."""
    return [
        (35.211, 0.7, (2.03972, 40.4)),  # 1
        (4.701, 1.62, None),
        (7.481, 1.32, (2.10205, 16.8)),
        (12.108, d4, None),
        (4.48, 2.09, (1.85135, 40.1)),  # 5
        (-17.619, 0.47, (1.80518, 25.5)),
        (3.782, 0.55, None),
        (14.413, 1.27, (1.55332, 71.7)),
        (-7.155, 0.19, None),
        (INF, d10, None),  # 10: stop
        (40.761, 1.4, (1.58313, 59.5)),
        (-18.847, d12, None),
        (INF, 0.8, (1.51633, 64.1)),
        (INF, d14, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US8665528B2/example-4")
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
