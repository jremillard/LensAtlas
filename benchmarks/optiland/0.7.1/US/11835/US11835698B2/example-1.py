"""US11835698B2/example-1: zoom lens, 13 elements, 28.84 to 67.9 mm, f/2.91. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 14

POSITIONS = {  # focal length, F-number, half field, d4, d9, d11, d19, d21, d25
    1: (28.84, 2.91, 32.65, 54.82, 8.83, 7.07, 2.19, 12.14, 13.48),
    2: (39.89, 2.91, None, 31.15, 10.86, 5.04, 1.51, 14.31, 19.38),
    3: (67.9, 2.91, None, 0.78, 14.92, 0.98, 4.8, 15.75, 27.78),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    22: (0.0, -1.08643e-04, 2.64276e-07, 5.41174e-11, -9.69154e-12, 3.59323e-14),
    23: (0.0, -9.39877e-05, 3.27521e-07, -8.60542e-10, -9.96928e-14, 4.9914e-15),
}  # fmt: skip


def rows(d4, d9, d11, d19, d21, d25):
    """Surfaces 1 to 25: radius, thickness, (index, Abbe number)."""
    return [
        (-428.142, 1.75, (1.804, 46.6)),  # 1
        (37.754, 9.55, None),
        (59.622, 2.67, (1.98612, 16.5)),
        (87.357, d4, None),
        (56.402, 1.0, (1.68893, 31.1)),  # 5
        (28.33, 7.81, (1.72916, 54.7)),
        (-95.065, 0.14, None),
        (29.059, 1.84, (1.497, 81.5)),
        (32.935, d9, None),
        (-45.321, 1.0, (1.63636, 35.4)),  # 10
        (592.135, d11, None),
        (37.952, 5.49, (2.00069, 25.5)),
        (-136.791, 0.5, None),
        (INF, 2.58, None),  # 14: stop
        (-69.09, 1.15, (1.85478, 24.8)),  # 15
        (21.06, 6.3, (1.497, 81.5)),
        (-66.549, 0.15, None),
        (50.733, 2.72, (1.72916, 54.7)),
        (-180.626, d19, None),
        (-66.439, 0.95, (1.60342, 38)),  # 20
        (41.895, d21, None),
        (-84.73, 2.3, (1.5311, 55.9)),
        (-10000.0, 0.15, None),
        (243.149, 2.87, (1.95906, 17.5)),
        (-108.768, d25, None),  # 25
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US11835698B2/example-1")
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
    lens = build(table, focal / f_number, angle or 0.0)
    out[f"f_{position}"] = value(lens.paraxial.f2())
    out[f"bf_{position}"] = paraxial_focus(lens)
    if angle:
        out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))
