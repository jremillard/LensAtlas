"""US12800892B2/example-1: zoom lens, 17 elements, 16.48 to 27.17 mm, f/2.88. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 14

POSITIONS = {  # focal length, F-number, half field, d9, d11, d13, d29
    1: (16.48, 2.88, 47.52, 23.28, 6.26, 4.76, 4.52),
    2: (20.0, 2.88, 43.53, 13.64, 7.23, 3.79, 8.26),
    3: (27.17, 2.88, 37.44, 1.33, 8.47, 2.54, 15.96),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    3: (0.0, -1.09451e-05, 4.50666e-10, -1.50489e-10, 4.7324e-13, -9.51176e-16),
    28: (0.0, -9.63028e-05, 7.20183e-08, 1.667e-09, -1.33893e-11, 3.80428e-14),
    29: (0.0, -4.66095e-05, 1.56445e-07, 1.63379e-09, -1.04456e-11, 2.08882e-14),
}  # fmt: skip


def rows(d9, d11, d13, d29):
    """Surfaces 1 to 31: radius, thickness, (index, Abbe number)."""
    return [
        (88.348, 1.4, (1.95375, 32.3)),  # 1
        (23.448, 0.05, (1.53344, 52.7)),
        (20.527, 6.84, None),
        (79.576, 1.2, (1.48749, 70.2)),
        (23.135, 8.51, None),  # 5
        (-45.566, 1.1, (1.497, 81.7)),
        (54.458, 0.12, None),
        (41.235, 6.1, (1.90043, 37.4)),
        (-79.023, d9, None),
        (48.326, 2.05, (1.7725, 49.6)),  # 10
        (167.459, d11, None),
        (-27.423, 0.85, (1.60311, 60.6)),
        (INF, d13, None),
        (INF, 0.84, None),  # 14: stop
        (65.416, 5.06, (1.497, 81.7)),  # 15
        (-27.205, 0.15, None),
        (41.064, 7.35, (1.497, 81.7)),
        (-19.198, 0.95, (1.83481, 42.7)),
        (-81.206, 5.25, None),
        (-64.814, 2.07, (1.90366, 31.3)),  # 20
        (-28.769, 0.9, (1.6134, 44.3)),
        (108.154, 1.82, None),
        (31.407, 7.09, (1.497, 81.7)),
        (-31.407, 0.25, None),
        (30.238, 7.77, (1.53775, 74.7)),  # 25
        (-22.679, 1.0, (1.83481, 42.7)),
        (29.093, 3.93, None),
        (-69.646, 1.7, (1.58283, 59.5)),
        (-1000.0, d29, None),
        (-104.423, 6.93, (1.48749, 70.2)),  # 30
        (-28.354, 10.24, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US12800892B2/example-1")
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
    out[f"bf_{position}"] = paraxial_focus(lens)
    out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))
