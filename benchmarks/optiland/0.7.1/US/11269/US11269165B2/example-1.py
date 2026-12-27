"""US11269165B2/example-1: zoom lens, 14 elements, 24.72 to 67.9 mm, f/4.12. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 10

POSITIONS = {  # focal length, F-number, half field, d2, d9, d19, d21, d23, d26
    1: (24.72, 4.12, 41.5, 0.7, 13.47, 2.5, 13.15, 0.8, 12.5),
    2: (44.11, 4.12, None, 10.38, 4.16, 3.82, 11.84, 8.42, 17.92),
    3: (67.9, 4.12, None, 25.91, 1.83, 2.5, 13.15, 14.52, 24.86),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    17: (-1.0, -4.77064e-05, -7.03387e-08, 9.45719e-11, -9.33095e-13, -4.59154e-15),
    22: (-1.0, 1.90579e-05, -1.16385e-07, 1.83169e-09, -1.03752e-11, -2.09143e-14),
    23: (-1.0, 3.85448e-06, -1.22574e-07, 1.15603e-09, -7.76835e-12, 1.22075e-14),
}  # fmt: skip


def rows(d2, d9, d19, d21, d23, d26):
    """Surfaces 1 to 26: radius, thickness, (index, Abbe number)."""
    return [
        (61.653, 6.43, (1.55032, 75.5)),  # 1
        (1155.076, d2, None),
        (32.781, 1.1, (1.83481, 42.7)),
        (15.055, 8.37, None),
        (-62.356, 0.9, (1.55032, 75.5)),  # 5
        (16.818, 4.18, (1.85478, 24.8)),
        (83.016, 3.8, None),
        (-24.903, 1.0, (2.0509, 26.9)),
        (-42.546, d9, None),
        (INF, 0.5, None),  # 10: stop
        (26.766, 3.17, (1.6968, 55.5)),
        (-180.403, 5.17, None),
        (-18.532, 0.8, (1.65412, 39.7)),
        (-79.1, 1.04, None),
        (27.363, 6.02, (1.497, 81.5)),  # 15
        (-24.45, 0.3, None),
        (50.011, 5.22, (1.61881, 63.9)),
        (-16.901, 0.8, (2.001, 29.1)),
        (-27.558, d19, None),
        (38.596, 0.7, (1.83481, 42.7)),  # 20
        (18.701, d21, None),
        (-18.185, 1.8, (1.58313, 59.4)),
        (-58.608, d23, None),
        (317.669, 5.49, (1.92286, 20.9)),
        (-45.002, 1.6, (1.83481, 42.7)),  # 25
        (-107.742, d26, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US11269165B2/example-1")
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
