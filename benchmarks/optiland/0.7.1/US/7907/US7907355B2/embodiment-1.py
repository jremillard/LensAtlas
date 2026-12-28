"""US7907355B2/embodiment-1: zoom lens, 25 elements, 8 to 120 mm, f/2.5 to 4.6. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 36

POSITIONS = {  # focal length, F-number, half field, d22, d32, d35, d52
    1: (8.0, 2.5, 34.51, 0.68, 50.05, 4.6, 7.196516),
    2: (30.98, 2.5, 10.07, 33.39, 11.16, 10.78, 7.201726),
    3: (120.0, 4.6, 2.62, 47.86, 5.3, 2.18, 7.114235),
}


def rows(d22, d32, d35, d52):
    """Surfaces 1 to 52: radius, thickness, (index, Abbe number)."""
    return [
        (94.65, 2.1, (1.7725, 49.6)),  # 1
        (36.752, 15.97, None),
        (-190.229, 1.85, (1.7725, 49.6)),
        (102.0, 0.09, None),
        (61.224, 6.01, (1.92286, 18.9)),  # 5
        (168.668, 5.02, None),
        (-660.854, 4.92, (1.50137, 56.4)),
        (-101.149, 9.99, None),
        (-143.427, 8.15, (1.497, 81.5)),
        (-38.29, 1.6, (1.71736, 29.5)),  # 10
        (-59.116, 3.5, None),
        (INF, 2.5, (1.51633, 64.1)),
        (INF, 5.8, (1.4165, 52.2)),
        (INF, 2.5, (1.51633, 64.1)),
        (INF, 3.5, None),  # 15
        (176.361, 1.5, (1.68893, 31.1)),
        (40.567, 7.54, (1.497, 81.5)),
        (520.175, 0.15, None),
        (83.655, 5.26, (1.48749, 70.2)),
        (-390.81, 0.15, None),  # 20
        (56.725, 6.02, (1.60311, 60.6)),
        (-537.545, d22, None),
        (98.506, 1.0, (1.83481, 42.7)),
        (14.784, 2.97, None),
        (-36.707, 0.75, (1.83481, 42.7)),  # 25
        (34.012, 0.84, None),
        (24.947, 3.73, (1.80518, 25.4)),
        (-26.633, 0.41, None),
        (-20.435, 0.75, (1.83481, 42.7)),
        (50.127, 0.99, None),  # 30
        (54.86, 1.7, (1.64769, 33.8)),
        (-93.515, d32, None),
        (-31.241, 0.75, (1.7432, 49.3)),
        (45.029, 2.88, (1.80515, 25.5)),
        (-684.725, d35, None),  # 35
        (INF, 1.5, None),  # 36: stop
        (100.728, 5.74, (1.51633, 64.1)),
        (-34.413, 0.2, None),
        (164.84, 4.21, (1.50127, 56.5)),
        (-57.087, 0.2, None),  # 40
        (54.714, 7.48, (1.50127, 56.5)),
        (-30.663, 1.0, (2.0033, 28.3)),
        (-217.188, 40.28, None),
        (63.829, 0.8, (1.83481, 42.7)),
        (25.036, 6.47, (1.54814, 45.8)),  # 45
        (-29.016, 3.21, None),
        (-88.578, 3.21, (1.48749, 70.2)),
        (-19.574, 0.8, (1.883, 40.8)),
        (-52.436, 5.19, None),
        (INF, 33.0, (1.60859, 46.4)),  # 50
        (INF, 13.2, (1.51633, 64.2)),
        (INF, d52, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US7907355B2/embodiment-1")
    lens.surfaces.add(index=0, thickness=INF)
    for i, (radius, thickness, glass) in enumerate(table, start=1):
        lens.surfaces.add(
            index=i,
            radius=radius,
            thickness=thickness,
            material=AbbeMaterial(*glass, model="buchdahl") if glass else "air",
            is_stop=i == STOP,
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
    # From surface 49, the last one with power, with the plates as thickness / index.
    out[f"bf_{position}"] = paraxial_focus(lens) + (
        sum(t / (glass[0] if glass else 1) for _, t, glass in table[48:-1])
    )
    out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))
