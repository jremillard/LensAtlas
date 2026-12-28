"""US8526117B2/example-1: zoom lens, 14 elements, 5.01 to 47.93 mm, f/1.85 to 2.88. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 14

POSITIONS = {  # focal length, F-number, half field, d5, d13, d14, d20, d23, d26
    1: (5.01, 1.85, 34.72, 1.02, 19.18, 14.49, 2.3, 4.2, 4.92),
    2: (25.3, 2.62, 7.82, 16.1, 6.4, 4.77, 9.72, 7.24, 1.89),
    3: (47.93, 2.88, 4.14, 21.4, 2.68, 2.35, 10.57, 6.44, 2.68),
}

ASPHERES = {  # surface: K, A4, A6, A8
    15: (-0.0181913, -2.86139e-05, 3.12186e-07, 1.15908e-09),
    16: (0.0, 9.85637e-05, 3.76346e-07, 0.0),
    23: (0.0, 5.53659e-05, -1.69511e-07, 0.0),
}  # fmt: skip


def rows(d5, d13, d14, d20, d23, d26):
    """Surfaces 1 to 28: radius, thickness, (index, Abbe number)."""
    return [
        (51.977, 1.3, (1.84666, 23.8)),  # 1
        (26.388, 5.64, (1.51633, 64.1)),
        (574.024, 0.15, None),
        (27.403, 3.42, (1.804, 46.6)),
        (107.773, d5, None),  # 5
        (76.775, 0.9, (1.883, 40.8)),
        (7.936, 3.07, None),
        (185.26, 0.9, (1.83481, 42.7)),
        (21.631, 1.92, None),
        (-19.663, 0.8, (1.83481, 42.7)),  # 10
        (-347.805, 0.15, None),
        (28.445, 2.36, (1.94595, 18)),
        (-65.38, d13, None),
        (INF, d14, None),  # 14: stop
        (12.632, 4.02, (1.58313, 59.4)),  # 15
        (-45.714, 3.18, None),
        (27.376, 0.8, (1.84666, 23.8)),
        (9.481, 0.68, None),
        (10.918, 3.74, (1.48749, 70.2)),
        (-16.949, d20, None),  # 20
        (-22.202, 1.2, (1.84666, 23.8)),
        (-10.504, 0.7, (1.58313, 59.4)),
        (17.241, d23, None),
        (18.707, 3.25, (1.713, 53.9)),
        (-11.247, 0.8, (1.94595, 18)),  # 25
        (-24.849, d26, None),
        (INF, 1.94, (1.51633, 64.1)),
        (INF, 1.99, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US8526117B2/example-1")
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
    # From surface 26, the last one with power, with the plates as thickness / index.
    out[f"bf_{position}"] = paraxial_focus(lens) + (
        sum(t / (glass[0] if glass else 1) for _, t, glass in table[25:-1])
    )
    out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))
