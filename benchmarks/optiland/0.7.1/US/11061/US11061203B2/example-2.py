"""US11061203B2/example-2: zoom lens, 12 elements, 12.21 to 47.63 mm, f/1.75 to 4. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 7

POSITIONS = {  # focal length, F-number, half field, d6, d15, d17, d22
    1: (12.21, 1.75, 41.36, 49.0, 2.94, 2.73, 9.09),
    2: (24.27, 2.87, 23.89, 26.0, 12.51, 22.61, 2.64),
    3: (47.63, 4.0, 12.72, 3.0, 42.45, 13.72, 4.59),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    8: (0.0, -7.26616e-06, 8.82597e-09, -3.76146e-11, 0.0, 0.0),
    9: (0.0, 3.29007e-06, 1.07738e-08, -4.05256e-11, -9.6282e-14, 4.28769e-16),
}  # fmt: skip


def rows(d6, d15, d17, d22):
    """Surfaces 1 to 24: radius, thickness, (index, Abbe number)."""
    return [
        (200.063, 2.0, (1.83481, 42.7)),  # 1
        (21.268, 13.17, None),
        (-40.215, 1.5, (1.48749, 70.2)),
        (682.578, 2.46, None),
        (69.659, 2.54, (1.89286, 20.4)),  # 5
        (387.657, d6, None),
        (INF, 0.71, None),  # 7: stop
        (35.502, 5.79, (1.58313, 59.4)),
        (-57.306, 1.0, None),
        (16.439, 5.07, (1.48749, 70.2)),  # 10
        (45.314, 1.0, (1.56732, 42.8)),
        (14.436, 3.82, None),
        (83.34, 1.0, (1.90366, 31.3)),
        (23.068, 5.64, (1.497, 81.5)),
        (-31.39, d15, None),  # 15
        (-46.384, 1.0, (1.497, 81.5)),
        (75.034, d17, None),
        (21.655, 4.54, (1.83481, 42.7)),
        (66.936, 1.2, (1.68893, 31.1)),
        (17.04, 2.35, None),  # 20
        (27.225, 5.84, (1.497, 81.5)),
        (-64.216, d22, None),
        (INF, 1.2, (1.51633, 64.1)),
        (INF, 5.35, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US11061203B2/example-2")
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
