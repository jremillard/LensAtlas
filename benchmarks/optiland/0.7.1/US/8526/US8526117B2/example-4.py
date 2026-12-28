"""US8526117B2/example-4: zoom lens, 14 elements, 5.66 to 54.22 mm, f/1.85 to 2.88. Optiland 0.7.1.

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
    1: (5.66, 1.85, 31.51, 1.2, 15.12, 20.38, 2.33, 4.98, 4.92),
    2: (20.0, 2.62, 9.85, 13.29, 5.24, 12.56, 7.95, 7.05, 2.85),
    3: (54.22, 2.88, 3.66, 17.52, 2.5, 2.5, 16.51, 7.94, 1.97),
}

ASPHERES = {  # surface: K, A4, A6, A8
    15: (-0.319676, -2.61669e-05, 2.08299e-07, 3.81647e-10),
    16: (0.0, 7.06333e-05, 1.12784e-07, 0.0),
    23: (0.0, 6.25383e-05, -1.53421e-07, 0.0),
}  # fmt: skip


def rows(d5, d13, d14, d20, d23, d26):
    """Surfaces 1 to 28: radius, thickness, (index, Abbe number)."""
    return [
        (54.943, 1.3, (1.84666, 23.8)),  # 1
        (28.403, 6.56, (1.51633, 64.1)),
        (5458.963, 0.15, None),
        (28.888, 6.63, (1.804, 46.6)),
        (121.639, d5, None),  # 5
        (223.127, 0.9, (1.883, 40.8)),
        (8.532, 2.88, None),
        (321.652, 0.9, (1.83481, 42.7)),
        (35.177, 1.7, None),
        (-20.286, 0.8, (1.83481, 42.7)),  # 10
        (69.172, 0.15, None),
        (27.272, 2.51, (1.94595, 18)),
        (-60.198, d13, None),
        (INF, d14, None),  # 14: stop
        (12.522, 3.86, (1.58313, 59.4)),  # 15
        (-47.133, 2.45, None),
        (43.029, 0.8, (1.84666, 23.8)),
        (11.492, 0.46, None),
        (14.538, 3.78, (1.48749, 70.2)),
        (-18.246, d20, None),  # 20
        (-23.746, 1.51, (1.84666, 23.8)),
        (-10.973, 2.55, (1.58313, 59.4)),
        (47.41, d23, None),
        (30.958, 2.93, (1.713, 53.9)),
        (-11.279, 0.8, (1.94595, 18)),  # 25
        (-25.336, d26, None),
        (INF, 1.94, (1.51633, 64.1)),
        (INF, 1.98, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US8526117B2/example-4")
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
