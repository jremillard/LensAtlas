"""US9588324B2/example-5: zoom lens, 13 elements, 12.4 to 35.71 mm, f/1.8 to 2.42. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 12

POSITIONS = {  # focal length, F-number, half field, d3, d9, d11, d20, d24
    1: (12.4, 1.8, 45.89, 0.5, 7.82, 8.82, 5.06, 0.5),
    2: (21.0, 2.2, None, 9.21, 4.71, 4.7, 3.77, 6.5),
    3: (35.71, 2.42, None, 13.74, 3.5, 0.85, 1.93, 17.68),
}

ASPHERES = {  # surface: K, A4, A6, A8
    6: (0.0, -2.81467e-05, 3.09834e-07, -9.63665e-10),
    7: (0.0, -4.86669e-05, 3.31061e-07, -1.34659e-09),
    10: (0.0, 1.1573e-05, 2.74006e-08, 0.0),
    13: (0.0, -1.70391e-05, 3.30338e-08, -7.73732e-11),
    14: (0.0, 2.69949e-05, -2.00715e-08, 0.0),
    20: (0.0, 9.98703e-05, 2.72487e-08, 2.46088e-09),
    24: (0.0, -5.1523e-05, 6.99408e-08, 0.0),
}  # fmt: skip


def rows(d3, d9, d11, d20, d24):
    """Surfaces 1 to 26: radius, thickness, (index, Abbe number)."""
    return [
        (48.222, 1.2, (1.92286, 20.88)),  # 1
        (38.174, 5.51, (1.72916, 54.68)),
        (497.836, d3, None),
        (328.273, 0.7, (1.8061, 40.92)),
        (14.018, 5.32, None),  # 5
        (77.529, 0.7, (1.85135, 40.1)),
        (22.181, 0.9, None),
        (29.124, 2.84, (1.94595, 17.98)),
        (-656.103, d9, None),
        (-16.079, 0.7, (1.85135, 40.1)),  # 10
        (-33.5, d11, None),
        (INF, 1.2, None),  # 12: stop
        (20.113, 7.0, (1.7432, 49.34)),
        (-32.515, 1.75, None),
        (24.856, 6.15, (1.59201, 67.02)),  # 15
        (-17.819, 0.7, (1.92286, 20.88)),
        (-188.178, 2.95, None),
        (-70.65, 0.7, (1.85135, 40.1)),
        (14.828, 6.24, (1.58313, 59.38)),
        (-17.279, d20, None),  # 20
        (-35.139, 2.94, (1.94595, 17.98)),
        (-17.515, 1.99, None),
        (-13.833, 0.8, (1.85135, 40.1)),
        (-67.837, d24, None),
        (INF, 4.0, (1.51633, 64.14)),  # 25
        (INF, 1.0, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US9588324B2/example-5")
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
    if angle:
        out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))
