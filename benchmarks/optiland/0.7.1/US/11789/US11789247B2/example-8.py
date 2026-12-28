"""US11789247B2/example-8: zoom lens, 11 elements, 6 to 17.7 mm, f/2.88 to 4.63. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 9

POSITIONS = {  # focal length, F-number, half field, d8, d9, d16, d18, d20
    1: (6.0, 2.88, 47.2, 14.37, 1.36, 2.01, 1.44, 1.6),
    2: (9.6, 3.55, 37.83, 7.35, 1.06, 3.97, 4.26, 2.15),
    3: (17.7, 4.63, 24.03, 1.98, 1.0, 8.32, 11.65, 1.0),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    3: (0.0, 1.30686e-03, -3.6648e-05, 8.27749e-07, -1.0926e-08, 7.3886e-11, -1.90474e-13),
    4: (0.0, 1.38307e-03, -2.83353e-05, 1.12519e-07, 2.11604e-08, -5.74648e-10, 4.59013e-12),
    10: (0.0, -6.61407e-05, -9.98056e-07, 1.80942e-07, -1.0807e-08, 3.01433e-10, 0.0),
    11: (0.0, 2.13642e-04, -1.85325e-06, 1.94407e-07, -1.1486e-08, 3.45297e-10, 0.0),
    18: (0.0, 1.95983e-04, -1.36279e-05, 2.57844e-06, -2.99184e-07, 1.72626e-08, -3.88621e-10),
    21: (0.0, 9.58672e-06, -2.78386e-07, 5.96411e-10, -2.30074e-12, 0.0, 0.0),
}  # fmt: skip


def rows(d8, d9, d16, d18, d20):
    """Surfaces 1 to 26: radius, thickness, (index, Abbe number)."""
    return [
        (17.097, 0.9, (2.001, 29.1)),  # 1
        (8.532, 2.01, None),
        (33.98, 0.85, (1.61881, 63.9)),
        (10.566, 4.87, None),
        (-16.476, 0.55, (1.59282, 68.6)),  # 5
        (62.14, 0.1, None),
        (23.195, 1.89, (1.89286, 20.4)),
        (-226.162, d8, None),
        (INF, d9, None),  # 9: stop
        (8.168, 2.69, (1.83441, 37.3)),  # 10
        (-30.91, 0.73, None),
        (-39.24, 0.5, (1.7552, 27.5)),
        (23.586, 0.37, None),
        (21.518, 0.45, (2.0033, 28.3)),
        (5.299, 4.34, (1.53775, 74.7)),  # 15
        (-11.873, d16, None),
        (-37.146, 0.5, (1.62263, 58.2)),
        (28.833, d18, None),
        (119.94, 2.76, (1.497, 81.5)),
        (-20.643, d20, None),  # 20
        (-84.339, 1.12, (1.5316, 55.8)),
        (-36.553, 4.43, None),
        (INF, 0.59, (1.51633, 64.1)),
        (INF, 0.71, None),
        (INF, 0.5, (1.51633, 64.1)),  # 25
        (INF, 1.2, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US11789247B2/example-8")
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
    # From surface 22, the last one with power, with the plates as thickness / index.
    out[f"bf_{position}"] = paraxial_focus(lens) + (
        sum(t / (glass[0] if glass else 1) for _, t, glass in table[21:-1])
    )
    out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))
