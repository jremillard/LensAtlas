"""US7880975B2/embodiment-3: zoom lens, 11 elements, 4.34 to 128.99 mm, f/2.09 to 5.55. Optiland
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

POSITIONS = {  # focal length, F-number, half field, d5, d10, d11, d16, d19
    1: (4.34, 2.09, 41.45, 0.8, 18.92, 12.99, 3.63, 5.43),
    2: (8.59, 2.61, 24.02, 7.67, 11.47, 7.17, 10.75, 7.58),
    3: (128.99, 5.55, 1.7, 29.7, 0.22, 0.73, 28.04, 0.52),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    4: (-0.690232, 2.08798e-06, 1.5247e-09, -1.66372e-12, 4.95226e-15),
    6: (53.567, 3.77703e-05, 4.79667e-06, -8.42688e-08, 5.07479e-10),
    7: (0.396248, -2.52616e-04, 1.86061e-06, 2.44011e-07, -6.90715e-09),
    12: (-1.21201, 3.04721e-04, 2.56533e-06, 1.20723e-08, 2.37557e-11),
    14: (-1349.17, 4.18104e-05, -1.16105e-05, 4.11624e-07, -4.08921e-09),
    17: (0.158077, -5.01736e-05, 1.26146e-07, -1.59819e-09, 1.42237e-11),
}  # fmt: skip


def rows(d5, d10, d11, d16, d19):
    """Surfaces 1 to 21: radius, thickness, (index, Abbe number)."""
    return [
        (56.765, 1.7, (1.84666, 23.9)),  # 1
        (36.943, 5.72, (1.43875, 95)),
        (-422.109, 0.1, None),
        (30.32, 5.16, (1.618, 63.3)),
        (217.098, d5, None),  # 5
        (-66.412, 1.0, (2.0033, 28.3)),
        (8.486, 3.77, None),
        (-21.436, 0.9, (1.62041, 60.3)),
        (14.912, 2.04, (1.92286, 18.9)),
        (-64.874, d10, None),  # 10
        (INF, d11, None),  # 11: stop
        (7.507, 3.68, (1.801, 35)),
        (234.148, 0.7, None),
        (90.643, 0.6, (2.0033, 28.3)),
        (5.015, 3.6, (1.497, 81.5)),  # 15
        (INF, d16, None),
        (25.113, 4.16, (1.816, 46.6)),
        (-11.264, 0.5, (1.84666, 23.9)),
        (-22.082, d19, None),
        (INF, 0.75, (1.51633, 64.1)),  # 20
        (INF, 3.48, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US7880975B2/embodiment-3")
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
    # From surface 19, the last one with power, with the plates as thickness / index.
    out[f"bf_{position}"] = paraxial_focus(lens) + (
        sum(t / (glass[0] if glass else 1) for _, t, glass in table[18:-1])
    )
    out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))
