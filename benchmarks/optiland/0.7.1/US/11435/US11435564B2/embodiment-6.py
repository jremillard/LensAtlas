"""US11435564B2/embodiment-6: zoom lens, 24 elements, 25.99 to 250 mm, f/2.74 to 3.67. Optiland
0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 24

POSITIONS = {  # focal length, F-number, half field, d13, d15, d20, d23, d29
    1: (25.99, 2.74, 29.65, 0.99, 7.07, 53.85, 1.14, 14.16),
    2: (80.0, 2.73, 10.48, 39.96, 8.12, 2.88, 18.49, 7.77),
    3: (152.7, 2.73, 5.54, 53.81, 8.49, 2.72, 10.95, 1.25),
    4: (250.0, 3.67, 3.39, 59.68, 8.65, 2.44, 1.0, 5.45),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    6: (-13.6164, -5.4782e-07, 1.69183e-10, -6.27547e-14, 1.86301e-17, -2.68042e-21),
    20: (-1440.49, -1.54898e-05, 4.39167e-08, -2.59856e-10, 8.04212e-13, -1.14217e-15),
    25: (-1.29956, -2.63459e-06, 1.05204e-09, -2.81904e-13, -1.13316e-15, 1.48187e-18),
}  # fmt: skip


def rows(d13, d15, d20, d23, d29):
    """Surfaces 1 to 43: radius, thickness, (index, Abbe number)."""
    return [
        (-187.659, 2.8, (1.74951, 35.3)),  # 1
        (143.818, 1.8, None),
        (147.158, 5.16, (1.95906, 17.5)),
        (303.603, 5.74, None),
        (1537.645, 9.45, (1.60311, 60.6)),  # 5
        (-142.756, 10.81, None),
        (170.407, 2.5, (1.84666, 23.8)),
        (87.795, 8.94, (1.43875, 94.7)),
        (574.352, 6.93, None),
        (129.205, 10.24, (1.43387, 95.1)),  # 10
        (-264.982, 0.2, None),
        (72.135, 9.53, (1.59522, 67.7)),
        (310.034, d13, None),
        (144.969, 0.95, (1.755, 52.3)),
        (19.033, d15, None),  # 15
        (-33.065, 0.75, (1.497, 81.5)),
        (85.153, 5.79, (1.8, 29.8)),
        (-27.252, 1.16, None),
        (-22.927, 1.0, (1.76385, 48.5)),
        (-285.604, d20, None),  # 20
        (-70.473, 4.16, (1.8081, 22.8)),
        (-32.621, 1.0, (1.90525, 35)),
        (-154.205, d23, None),
        (INF, 0.89, None),  # 24: stop
        (70.399, 7.3, (1.59522, 67.7)),  # 25
        (-59.092, 0.18, None),
        (3853.854, 1.1, (1.85478, 24.8)),
        (124.194, 3.7, (1.48749, 70.2)),
        (-275.184, d29, None),
        (61.945, 1.2, (2.001, 29.1)),  # 30
        (44.184, 1.34, None),
        (44.314, 6.25, (1.48749, 70.2)),
        (-454.249, 42.86, None),
        (426.69, 7.89, (1.43875, 94.7)),
        (-45.145, 0.85, None),  # 35
        (202.166, 9.07, (1.8081, 22.8)),
        (-30.268, 0.9, (1.95375, 32.3)),
        (239.672, 0.8, None),
        (56.832, 9.11, (1.48749, 70.2)),
        (-34.607, 1.0, (2.001, 29.1)),  # 40
        (55.336, 0.91, None),
        (46.28, 8.05, (1.64769, 33.8)),
        (-87.145, 44.16, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US11435564B2/embodiment-6")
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
