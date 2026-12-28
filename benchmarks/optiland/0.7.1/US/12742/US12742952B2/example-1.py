"""US12742952B2/example-1: zoom lens, 21 elements, 20 to 50 mm, f/2.3. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 23

POSITIONS = {  # focal length, F-number, half field, d13, d20, d22, d25
    1: (20.0, 2.3, 49.24, 1.4, 29.79, 3.27, 23.84),
    2: (35.0, 2.3, 33.54, 34.57, 2.45, 11.21, 10.06),
    3: (50.0, 2.3, 24.89, 50.76, 1.76, 3.27, 2.5),
}

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (0.0, 3.52488e-06, -2.13035e-09, 1.49204e-12, -8.07214e-16, 3.18248e-19, -8.31641e-23, 1.10117e-26),
    7: (0.0, -1.87828e-06, 7.70106e-10, -1.59518e-12, 3.02788e-15, -3.4603e-18, 2.16738e-21, -5.6667e-25),
    25: (0.0, 1.75719e-06, 3.2899e-10, -4.90716e-13, 0.0, 0.0, 0.0, 0.0),
}  # fmt: skip


def rows(d13, d20, d22, d25):
    """Surfaces 1 to 40: radius, thickness, (index, Abbe number)."""
    return [
        (1000.0, 2.6, (1.788, 47.4)),  # 1
        (32.256, 23.95, None),
        (-88.377, 1.9, (1.76385, 48.5)),
        (88.377, 5.66, None),
        (114.091, 8.79, (1.84666, 23.8)),  # 5
        (-260.864, 3.67, None),
        (129.142, 12.01, (1.59522, 67.7)),
        (-91.536, 7.58, None),
        (904.821, 2.1, (1.80518, 25.4)),
        (52.963, 10.78, (1.43875, 94.7)),  # 10
        (317.068, 0.2, None),
        (114.339, 14.88, (1.72916, 54.7)),
        (-70.167, d13, None),
        (161.422, 1.25, (1.497, 81.5)),
        (40.138, 5.16, None),  # 15
        (-217.79, 1.25, (1.83481, 42.7)),
        (45.454, 4.15, (1.8081, 22.8)),
        (322.514, 5.05, None),
        (-45.032, 1.25, (1.76385, 48.5)),
        (-85.515, d20, None),  # 20
        (-116.625, 1.4, (1.43875, 94.7)),
        (1041.652, d22, None),
        (INF, 1.0, None),  # 23: stop
        (65.715, 5.25, (1.8061, 40.9)),
        (-428.432, d25, None),  # 25
        (33.05, 5.45, (1.51633, 64.1)),
        (60.689, 3.5, None),
        (56.772, 1.3, (2.001, 29.1)),
        (28.425, 11.14, (1.43875, 94.7)),
        (-72.765, 0.45, None),  # 30
        (105.407, 9.37, (1.8081, 22.8)),
        (-32.447, 1.3, (2.001, 29.1)),
        (-153.7, 0.62, None),
        (98.937, 1.2, (2.001, 29.1)),
        (22.799, 7.13, (1.497, 81.5)),  # 35
        (69.983, 2.1, None),
        (34.396, 5.67, (1.497, 81.5)),
        (98.78, 20.0, None),
        (INF, 2.8, (1.51633, 64.1)),
        (INF, 29.65, None),  # 40
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US12742952B2/example-1")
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
    # From surface 38, the last one with power, with the plates as thickness / index.
    out[f"bf_{position}"] = paraxial_focus(lens) + (
        sum(t / (glass[0] if glass else 1) for _, t, glass in table[37:-1])
    )
    out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))
