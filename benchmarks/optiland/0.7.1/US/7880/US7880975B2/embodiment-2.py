"""US7880975B2/embodiment-2: zoom lens, 11 elements, 4.41 to 133.55 mm, f/2.08 to 5.76. Optiland
0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 12

POSITIONS = {  # focal length, F-number, half field, d6, d11, d12, d17, d20
    1: (4.41, 2.08, 40.96, 0.64, 16.1, 10.84, 3.91, 6.7),
    2: (11.2, 3.02, 18.88, 11.65, 10.0, 2.76, 8.27, 9.85),
    3: (133.55, 5.76, 1.64, 33.48, 0.32, 0.89, 25.76, 0.66),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (-0.0157262, 6.81543e-07, -9.36881e-10, -1.39653e-13, 4.90456e-16),
    5: (-0.595662, 7.38431e-07, 2.08348e-09, 1.39412e-12, 9.59382e-16),
    7: (71.7114, 5.80513e-05, 6.28084e-06, -1.19491e-07, 8.08601e-10),
    8: (1.29222, -1.83147e-04, 3.55306e-06, 2.39677e-07, -7.25182e-09),
    13: (-0.827241, 1.28383e-04, 1.21406e-06, 3.87356e-08, -3.42505e-09),
    15: (-133.024, 3.48819e-04, -1.90377e-05, 7.4605e-07, -2.41929e-09),
    18: (4.36999, -4.16141e-05, -1.50184e-06, 4.6088e-08, -5.89428e-10),
}  # fmt: skip


def rows(d6, d11, d12, d17, d20):
    """Surfaces 1 to 22: radius, thickness, (index, Abbe number)."""
    return [
        (52.332, 1.7, (1.84666, 23.9)),  # 1
        (35.313, 0.3, None),
        (35.689, 5.66, (1.43875, 95)),
        (740.998, 0.1, None),
        (31.803, 4.99, (1.618, 63.3)),  # 5
        (191.478, d6, None),
        (-72.08, 1.0, (2.0033, 28.3)),
        (9.925, 3.51, None),
        (-17.186, 0.9, (1.62041, 60.3)),
        (13.285, 1.66, (1.92286, 18.9)),  # 10
        (-195.321, d11, None),
        (INF, d12, None),  # 12: stop
        (7.381, 3.52, (1.801, 35)),
        (868.366, 0.7, None),
        (33.106, 0.6, (2.0033, 28.3)),  # 15
        (4.669, 3.03, (1.497, 81.5)),
        (INF, d17, None),
        (21.826, 2.4, (1.83481, 42.7)),
        (-10.216, 0.5, (1.84666, 23.9)),
        (-34.417, d20, None),  # 20
        (INF, 0.75, (1.51633, 64.1)),
        (INF, 1.15, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US7880975B2/embodiment-2")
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
    # From surface 20, the last one with power, with the plates as thickness / index.
    out[f"bf_{position}"] = paraxial_focus(lens) + (
        sum(t / (glass[0] if glass else 1) for _, t, glass in table[19:-1])
    )
    out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))
