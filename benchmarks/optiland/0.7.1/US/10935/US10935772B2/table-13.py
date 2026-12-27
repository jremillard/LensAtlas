"""US10935772B2/table-13: zoom lens, 19 elements, 25.752 to 101.851 mm, f/4.12. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 14  # not given in the patent

POSITIONS = {  # focal length, F-number, half field, d5, d13, d20, d28, d30, d32
    1: (25.752, 4.123, 41.307, 1.0, 25.849, 4.201, 0.997, 9.581, 36.681),
    2: (51.482, 4.108, None, 17.096, 6.747, 2.583, 5.217, 13.836, 43.834),
    3: (101.851, 4.12, None, 42.593, 1.0, 1.0, 1.003, 20.242, 65.971),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    6: (0.0, 1.2837e-05, -2.1442e-08, 5.5949e-11, -1.1996e-13, 1.5377e-16),
    12: (0.0, -8.7531e-06, 8.6202e-08, -3.3258e-10, 5.1244e-13, -9.3573e-16),
    13: (0.0, -9.7742e-06, 7.6139e-08, -3.025e-10, 3.5047e-13, 0.0),
    21: (0.0, -5.5002e-06, -1.6789e-08, 8.741e-11, -3.4776e-13, 7.7049e-16),
    27: (0.0, -3.5514e-06, 2.9946e-08, 3.3719e-10, -1.8317e-12, 1.282e-14),
    28: (0.0, 7.9983e-06, -1.0254e-09, 7.7608e-10, -5.3802e-12, 2.7034e-14),
    29: (0.0, -1.2178e-05, 1.5756e-07, -1.0359e-09, 2.8436e-12, 0.0),
    30: (0.0, -1.5518e-05, 1.5764e-07, -1.0926e-09, 2.8672e-12, 2.0668e-15),
}  # fmt: skip


def rows(d5, d13, d20, d28, d30, d32):
    """Surfaces 1 to 34: radius, thickness, (index, Abbe number)."""
    return [
        (323.7548, 1.2, (1.92119, 23.96)),  # 1
        (162.8221, 5.378, (1.59282, 68.62)),
        (-416.6201, 0.2, None),
        (52.5783, 6.103, (1.59282, 68.62)),
        (117.8837, d5, None),  # 5
        (205.3924, 0.3, (1.5146, 49.96)),
        (92.8554, 1.0, (1.72916, 54.67)),
        (16.2034, 9.149, None),
        (-33.2034, 0.8, (1.497, 81.61)),
        (23.5127, 7.798, (1.72047, 34.71)),  # 10
        (-53.7846, 2.177, None),
        (-24.1046, 1.0, (1.85135, 40.1)),
        (-39.5928, d13, None),
        (INF, 1.0, None),  # 14: stop
        (33.5262, 0.8, (2.001, 29.13)),  # 15
        (22.1705, 7.146, (1.59282, 68.62)),
        (-24.7861, 0.8, (1.8061, 40.73)),
        (-1553.7806, 0.2, None),
        (45.5555, 3.337, (1.94595, 17.98)),
        (-11420.0602, d20, None),  # 20
        (73.0633, 5.117, (1.59282, 68.62)),
        (-34.4056, 0.8, (1.94595, 17.98)),
        (-44.4387, 0.2, None),
        (-252.4796, 0.8, (2.001, 29.13)),
        (21.7316, 3.716, (1.59282, 68.62)),  # 25
        (44.7795, 0.2, None),
        (32.9204, 6.239, (1.82098, 42.5)),
        (-56.3856, d28, None),
        (-177.3325, 1.0, (1.59201, 67.02)),
        (29.2491, d30, None),  # 30
        (-331.6955, 2.594, (1.8707, 40.73)),
        (-82.1148, d32, None),
        (INF, 2.0, (1.5168, 64.2)),
        (INF, 1.0, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US10935772B2/table-13")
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
