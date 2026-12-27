"""US8964302B2/example-4: zoom lens, 10 elements, 3.83 to 18.385 mm, f/3.98 to 6.53. Optiland
0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 13

POSITIONS = {  # focal length, F-number, half field, d6, d12, d13, d18, d20
    1: (3.83, 3.978, 45.25, 0.5, 5.963, 9.179, 2.0, 1.149),
    2: (10.0, 4.5, None, 4.125, 2.338, 4.665, 4.267, 3.396),
    3: (18.385, 6.528, None, 5.563, 0.9, 1.0, 7.37, 3.958),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    5: (0.0, -1.5228e-04, -8.8357e-07, 7.4493e-08, -4.5899e-09, -1.0472e-20),
    6: (0.0, 1.6162e-04, -1.0807e-06, 4.9184e-08, -3.4588e-09, 1.1864e-20),
    7: (0.0, 2.4991e-04, 3.1939e-05, -2.1248e-06, 0.0, -4.7889e-21),
    8: (0.5329, -3.0224e-03, -4.4638e-06, -2.8568e-06, -3.7233e-07, -3.8813e-21),
    14: (0.0, -5.7955e-04, -1.3733e-05, 6.9906e-07, -6.3412e-08, 0.0),
    15: (0.0, 9.9957e-04, -1.6767e-05, 5.5567e-07, -4.7156e-08, 0.0),
    18: (0.0, -5.1917e-04, 2.7281e-05, -6.384e-07, -2.3625e-08, 0.0),
    19: (0.0, -5.9562e-04, 6.4084e-04, -8.2563e-05, 2.3558e-06, -1.3765e-22),
    20: (0.0, -4.9051e-04, 6.6459e-04, -8.3212e-05, 2.7646e-06, -7.1137e-23),
    21: (0.0, 1.3635e-03, -7.8212e-05, 1.5954e-06, -1.3449e-08, 4.4192e-12),
    22: (0.0, 3.7006e-03, -2.1949e-04, 5.5607e-06, -5.1e-08, 0.0),
}  # fmt: skip


def rows(d6, d12, d13, d18, d20):
    """Surfaces 1 to 26: radius, thickness, (index, Abbe number)."""
    return [
        (122.224, 0.4, (2.0017, 20.6)),  # 1
        (8.624, 2.026, None),
        (INF, 7.9, (1.92286, 20.88)),
        (INF, 0.2, None),
        (11.55, 2.592, (1.7432, 49.29)),  # 5
        (-12.367, d6, None),
        (-9.751, 0.5, (1.8061, 40.88)),
        (4.956, 1.327, None),
        (11.679, 2.0, (1.84666, 23.78)),
        (-8.453, 0.705, None),  # 10
        (-5.529, 0.4, (1.91082, 35.25)),
        (-16.191, d12, None),
        (INF, d13, None),  # 13: stop
        (6.075, 2.979, (1.4971, 81.56)),
        (-8.479, 3.491, None),  # 15
        (236.566, 0.4, (2.001, 29.13)),
        (4.428, 2.527, (1.4971, 81.56)),
        (-11.299, d18, None),
        (-13.668, 0.6, (1.53071, 55.69)),
        (9.455, d20, None),  # 20
        (12.474, 3.409, (1.53071, 55.69)),
        (-7.809, 1.884, None),
        (INF, 0.5, (1.51633, 64.14)),
        (INF, 0.5, None),
        (INF, 0.5, (1.51633, 64.14)),  # 25
        (INF, 0.37, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US8964302B2/example-4")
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
