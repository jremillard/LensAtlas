"""US8964302B2/example-6: zoom lens, 10 elements, 3.83 to 25.739 mm, f/4.12 to 6.25. Optiland
0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 11

POSITIONS = {  # focal length, F-number, half field, d6, d10, d11, d16, d18
    1: (3.83, 4.116, 45.25, 0.5, 8.9, 8.65, 3.284, 1.058),
    2: (10.06, 4.964, None, 3.918, 5.482, 3.037, 4.37, 5.584),
    3: (25.739, 6.253, None, 8.7, 0.7, 0.7, 4.547, 7.745),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    5: (0.0, -1.7949e-04, -2.381e-06, 9.4545e-08, -1.7142e-09),
    6: (0.0, 1.7739e-04, -2.1285e-06, 9.6717e-08, -1.5927e-09),
    7: (0.0, -3.2747e-04, 2.1026e-04, -1.8754e-05, 4.9287e-07),
    8: (0.0, -6.2319e-03, 2.2049e-04, 2.3247e-05, -3.2134e-06),
    9: (0.0, -3.6001e-03, -1.3364e-04, 3.8108e-05, -9.4058e-07),
    10: (0.0, -1.5782e-03, -1.0797e-04, 6.8834e-06, 4.4505e-08),
    12: (0.0, -5.8267e-04, -3.6553e-06, -1.1809e-06, 5.098e-08),
    13: (0.0, 7.8329e-04, -8.7977e-06, -7.6279e-07, 5.9016e-08),
    17: (0.0, 1.3864e-03, -5.101e-04, 4.4734e-05, 0.0),
    18: (0.0, 2.1483e-03, -5.2642e-04, 4.6063e-05, 0.0),
    19: (0.0, 9.5064e-04, -2.0628e-05, 2.5883e-06, -8.7695e-08),
    20: (0.0, 2.307e-03, -8.7741e-05, 6.6826e-06, -1.75e-07),
}  # fmt: skip


def rows(d6, d10, d11, d16, d18):
    """Surfaces 1 to 26: radius, thickness, (index, Abbe number)."""
    return [
        (117.473, 0.45, (2.00069, 25.46)),  # 1
        (9.32, 2.2, None),
        (INF, 8.2, (1.92286, 20.88)),
        (INF, 0.2, None),
        (10.695, 2.97, (1.61881, 63.85)),  # 5
        (-11.446, d6, None),
        (-10.644, 0.55, (1.75501, 51.16)),
        (3.633, 0.922, None),
        (6.947, 1.693, (1.63493, 23.9)),
        (-47.491, d10, None),  # 10
        (INF, d11, None),  # 11: stop
        (5.812, 2.634, (1.4971, 81.56)),
        (-10.8, 2.129, None),
        (76.902, 0.4, (1.883, 40.76)),
        (4.556, 2.914, (1.497, 81.61)),  # 15
        (-9.015, d16, None),
        (-23.315, 0.5, (1.83441, 37.28)),
        (9.144, d18, None),
        (30.76, 2.997, (1.53071, 55.69)),
        (-6.197, 0.4, None),  # 20
        (-18.0, 0.7, (1.94595, 17.98)),
        (-44.062, 1.378, None),
        (INF, 0.5, (1.51633, 64.14)),
        (INF, 0.5, None),
        (INF, 0.5, (1.51633, 64.14)),  # 25
        (INF, 0.37, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US8964302B2/example-6")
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
    # From surface 22, the last one with power, with the plates as thickness / index.
    out[f"bf_{position}"] = paraxial_focus(lens) + (
        sum(t / (glass[0] if glass else 1) for _, t, glass in table[21:-1])
    )
    if angle:
        out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))
