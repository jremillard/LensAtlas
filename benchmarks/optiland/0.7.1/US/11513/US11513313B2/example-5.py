"""US11513313B2/example-5: zoom lens, 18 elements, 26.96 to 59.03 mm, f/2.05 to 2.06. Optiland
0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 14

POSITIONS = {  # focal length, F-number, half field, d5, d13, d21, d29, d32
    1: (26.96, 2.05, 38.75, 4.84, 16.11, 5.83, 1.45, 26.37),
    2: (38.38, 2.05, 29.41, 15.74, 8.89, 2.61, 1.57, 32.98),
    3: (59.03, 2.06, 20.13, 29.53, 2.4, 0.98, 1.48, 40.7),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    6: (0.0, 5.33975e-06, -4.16853e-09, 1.2095e-11, -2.07542e-14, 2.33792e-17),
    13: (0.0, -1.42782e-06, -2.17995e-09, -3.8825e-12, 2.49763e-14, -4.87268e-17),
    18: (0.0, 2.64561e-06, -1.91946e-09, -2.0552e-12, 3.81185e-15, -1.75514e-18),
    28: (0.0, -4.42649e-05, 1.28218e-07, -2.04999e-10, -1.48969e-13, 7.20523e-16),
    29: (0.0, -3.1015e-05, 1.57698e-07, -2.81303e-10, 1.78277e-13, 1.99011e-16),
}  # fmt: skip


def rows(d5, d13, d21, d29, d32):
    """Surfaces 1 to 32: radius, thickness, (index, Abbe number)."""
    return [
        (155.037, 2.1, (1.8081, 22.8)),  # 1
        (70.116, 9.2, (1.72916, 54.7)),
        (195.501, 0.15, None),
        (57.008, 8.42, (1.7725, 49.6)),
        (142.617, d5, None),  # 5
        (214.923, 1.5, (1.85135, 40.1)),
        (21.096, 9.92, None),
        (-47.358, 0.9, (1.76385, 48.5)),
        (25.32, 8.34, (1.85478, 24.8)),
        (-50.621, 2.34, None),  # 10
        (-29.869, 5.59, (1.51742, 52.4)),
        (-18.475, 1.2, (1.883, 40.8)),
        (-41.822, d13, None),
        (INF, 0.3, None),  # 14: stop
        (66.026, 4.12, (1.72916, 54.7)),  # 15
        (364.26, 0.15, None),
        (45.771, 9.76, (1.804, 46.6)),
        (-76.427, 3.63, None),
        (-51.795, 1.5, (1.738, 32.3)),
        (27.337, 8.48, (1.497, 81.5)),  # 20
        (627.17, d21, None),
        (39.19, 7.32, (1.43875, 94.7)),
        (-169.944, 0.15, None),
        (35.976, 7.09, (1.59522, 67.7)),
        (-105.493, 0.3, None),  # 25
        (87.336, 1.1, (1.69895, 30.1)),
        (30.956, 5.54, None),
        (-979.971, 2.0, (1.854, 40.4)),
        (60.597, d29, None),
        (58.679, 1.2, (1.48749, 70.2)),  # 30
        (36.321, 5.66, (1.85025, 30.1)),
        (171.275, d32, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US11513313B2/example-5")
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
