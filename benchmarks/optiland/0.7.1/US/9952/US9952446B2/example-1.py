"""US9952446B2/example-1: zoom lens, 13 elements, 17.86 to 85.85 mm, f/1.85 to 2.47. Optiland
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

POSITIONS = {  # focal length, F-number, half field, d7, d12, d18, d21
    1: (17.86, 1.85, 9.54, 2.54, 18.63, 2.28, 4.01),
    2: (45.54, 2.03, 3.77, 13.84, 7.33, 3.25, 3.04),
    3: (85.85, 2.47, 2.0, 19.67, 1.51, 1.47, 4.82),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    14: (-0.336653, -4.89021e-05, 5.99943e-07, -2.26933e-09, 2.62646e-11),
    15: (0.0, 1.25621e-04, 1.19175e-07, 0.0, 0.0),
}  # fmt: skip


def rows(d7, d12, d18, d21):
    """Surfaces 1 to 25: radius, thickness, (index, Abbe number)."""
    return [
        (64.161, 4.7, (1.48749, 70.2)),  # 1
        (-182.207, 0.15, None),
        (26.543, 4.9, (1.497, 81.5)),
        (69.879, 8.69, None),
        (17.054, 5.0, (1.48749, 70.2)),  # 5
        (114.666, 1.0, (1.8061, 33.3)),
        (14.915, d7, None),
        (51.297, 0.6, (1.83481, 42.7)),
        (9.031, 4.6, None),
        (-12.251, 0.5, (1.48749, 70.2)),  # 10
        (14.567, 1.3, (1.85478, 24.8)),
        (389.773, d12, None),
        (INF, 1.5, None),  # 13: stop
        (13.353, 3.5, (1.6935, 53.2)),
        (-25.58, 1.76, None),  # 15
        (109.64, 0.6, (1.85478, 24.8)),
        (7.9, 4.5, (1.6968, 55.5)),
        (-19.963, d18, None),
        (164.928, 2.2, (1.94595, 18)),
        (-9.878, 0.5, (1.91082, 35.3)),  # 20
        (8.406, d21, None),
        (12.81, 2.6, (1.48749, 70.2)),
        (-16.683, 2.0, None),
        (INF, 2.34, (1.51633, 64.1)),
        (INF, 3.29, None),  # 25
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US9952446B2/example-1")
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
    # From surface 23, the last one with power, with the plates as thickness / index.
    out[f"bf_{position}"] = paraxial_focus(lens) + (
        sum(t / (glass[0] if glass else 1) for _, t, glass in table[22:-1])
    )
    out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))
