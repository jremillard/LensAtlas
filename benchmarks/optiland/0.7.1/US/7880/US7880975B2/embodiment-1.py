"""US7880975B2/embodiment-1: zoom lens, 11 elements, 4.92 to 127.52 mm, f/2.54 to 5.64. Optiland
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

POSITIONS = {  # focal length, F-number, half field, d5, d11, d12, d17, d20
    1: (4.92, 2.54, 37.89, 0.85, 22.29, 10.82, 6.26, 5.82),
    2: (12.34, 3.52, 17.25, 11.48, 15.8, 2.91, 10.04, 8.89),
    3: (127.52, 5.64, 1.72, 28.25, 0.65, 1.16, 26.39, 0.09),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    4: (0.206781, -1.88626e-06, -3.06976e-09, 4.86779e-13, -8.96638e-15),
    6: (169.656, -8.87159e-05, 7.53209e-06, -1.17061e-07, 6.795e-10),
    7: (0.843206, -3.10567e-04, 3.13866e-06, 2.25259e-07, -6.66218e-09),
    13: (-1.09108, 2.16722e-04, 2.10787e-06, -3.495e-08, -1.79005e-09),
    15: (-176.434, 2.98374e-04, -1.23138e-05, 5.76075e-07, -1.05209e-09),
    18: (3.36325, -1.60088e-05, -9.53894e-07, 3.38021e-08, -3.27966e-10),
}  # fmt: skip


def rows(d5, d11, d12, d17, d20):
    """Surfaces 1 to 22: radius, thickness, (index, Abbe number)."""
    return [
        (57.354, 1.7, (1.84666, 23.9)),  # 1
        (36.789, 5.79, (1.43875, 95)),
        (-365.826, 0.1, None),
        (29.485, 4.81, (1.618, 63.3)),
        (231.881, d5, None),  # 5
        (-111.48, 1.0, (2.0033, 28.3)),
        (9.244, 3.64, None),
        (-17.15, 0.9, (1.62041, 60.3)),
        (13.623, 0.0, None),
        (13.623, 1.92, (1.92286, 18.9)),  # 10
        (-132.561, d11, None),
        (INF, d12, None),  # 12: stop
        (7.374, 3.49, (1.801, 35)),
        (405.249, 0.7, None),
        (40.401, 0.6, (2.0033, 28.3)),  # 15
        (4.573, 2.83, (1.497, 81.5)),
        (INF, d17, None),
        (23.251, 1.87, (1.83481, 42.7)),
        (-16.973, 0.5, (1.84666, 23.9)),
        (-65.64, d20, None),  # 20
        (INF, 0.75, (1.51633, 64.1)),
        (INF, 3.55, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US7880975B2/embodiment-1")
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
