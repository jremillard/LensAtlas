"""US8243183B2/example-6: zoom lens, 12 elements, 4.46 to 21.1 mm, f/3.5 to 8.09. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 14

POSITIONS = {  # focal length, F-number, half field, d6, d11, d14, d22, d24
    1: (4.46, 3.5, 43.665, 1.44, 7.87, 8.96, 2.7, 2.81),
    2: (10.82, 4.69, None, 7.75, 1.56, 6.18, 6.19, 2.1),
    3: (21.1, 8.09, None, 8.95, 0.36, 0.3, 12.07, 2.09),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    5: (0.0, -4.78927e-05, 1.68625e-06, -1.54896e-08, 0.0),
    6: (0.319, 1.05793e-04, 1.78383e-06, -4.75593e-09, 5.90186e-11),
    7: (0.0, -1.26046e-04, 6.5708e-06, 0.0, 0.0),
    8: (0.0, -3.56766e-04, 8.24963e-06, 0.0, 0.0),
    15: (0.0, -3.51724e-04, -5.43471e-06, 0.0, 0.0),
    16: (0.0, 4.38931e-04, -6.11096e-06, 0.0, 0.0),
}  # fmt: skip


def rows(d6, d11, d14, d22, d24):
    """Surfaces 1 to 28: radius, thickness, (index, Abbe number)."""
    return [
        (23.42, 0.6, (2.00069, 25.46)),  # 1
        (7.139, 3.46, None),
        (INF, 8.0, (1.84666, 23.78)),
        (INF, 0.2, None),
        (26.501, 3.3, (1.6779, 55.34)),  # 5
        (-10.594, d6, None),
        (-12.081, 0.48, (1.8061, 40.92)),
        (33.072, 0.33, None),
        (48.022, 1.29, (1.92286, 18.9)),
        (-17.094, 0.49, (1.883, 40.76)),  # 10
        (30.808, d11, None),
        (22.885, 0.81, (1.92286, 18.9)),
        (24.638, 0.5, None),
        (INF, d14, None),  # 14: stop
        (7.817, 3.1, (1.52542, 55.78)),  # 15
        (-16.414, 0.1, None),
        (24.829, 2.9, (1.497, 81.54)),
        (-6.445, 0.5, (1.67003, 47.23)),
        (-10.25, 0.3, None),
        (8.129, 2.0, (1.497, 81.54)),  # 20
        (-30.192, 0.48, (2.00069, 25.46)),
        (4.366, d22, None),
        (-44.791, 1.8, (1.71736, 29.52)),
        (-10.005, d24, None),
        (INF, 0.5, (1.51633, 64.14)),  # 25
        (INF, 0.5, None),
        (INF, 0.5, (1.51633, 64.14)),
        (INF, 0.39, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US8243183B2/example-6")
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
    # From surface 24, the last one with power, with the plates as thickness / index.
    out[f"bf_{position}"] = paraxial_focus(lens) + (
        sum(t / (glass[0] if glass else 1) for _, t, glass in table[23:-1])
    )
    if angle:
        out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))
