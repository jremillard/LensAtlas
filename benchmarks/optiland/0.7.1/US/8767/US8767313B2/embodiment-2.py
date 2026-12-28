"""US8767313B2/embodiment-2: zoom lens, 26 elements, 8.2 to 164 mm, f/1.8 to 2.73. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 31

POSITIONS = {  # focal length, F-number, half field, d18, d27, d30
    1: (8.2, 1.8, 33.85, 0.48, 54.27, 4.4),
    2: (41.0, 1.8, 7.64, 38.9, 10.56, 9.7),
    3: (164.0, 2.73, 1.92, 51.52, 6.99, 0.64),
}

ASPHERES = {  # surface: K, A3, A4, ... A12
    19: (-375.315, -1.08113e-05, 1.78952e-05, -1.57636e-06, 1.17707e-07, 4.36413e-10, -7.93453e-10, 7.3462e-11, -5.9729e-12, 3.34942e-13, -7.26165e-15),
}  # fmt: skip


def rows(d18, d27, d30):
    """Surfaces 1 to 51: radius, thickness, (index, Abbe number)."""
    return [
        (-581.56, 3.6, (1.816, 46.6)),  # 1
        (114.534, 1.69, None),
        (135.266, 8.7, (1.7552, 27.5)),
        (-9473.376, 6.39, None),
        (-143.32, 3.3, (1.6968, 55.5)),  # 5
        (923.266, 1.98, None),
        (1350.079, 8.9, (1.59522, 67.7)),
        (-127.326, 0.18, None),
        (-1033.545, 3.2, (1.80518, 25.4)),
        (127.753, 0.41, None),  # 10
        (131.742, 12.01, (1.497, 81.5)),
        (-166.683, 11.46, None),
        (126.967, 9.3, (1.43387, 95.1)),
        (-408.403, 0.2, None),
        (93.759, 9.67, (1.497, 81.5)),  # 15
        (-1154.478, 0.2, None),
        (60.47, 6.73, (1.5924, 68.3)),
        (119.776, d18, None),
        (315.54, 1.0, (1.883, 40.8)),
        (16.281, 5.93, None),  # 20
        (-95.591, 6.59, (1.80518, 25.4)),
        (-15.769, 1.0, (1.755, 52.3)),
        (28.928, 0.68, None),
        (23.559, 5.61, (1.60342, 38)),
        (-38.858, 0.88, None),  # 25
        (-22.675, 1.0, (1.83481, 42.7)),
        (-68.101, d27, None),
        (-28.182, 1.0, (1.7432, 49.3)),
        (45.162, 2.8, (1.84666, 23.8)),
        (-2439.799, d30, None),  # 30
        (INF, 1.3, None),  # 31: stop
        (325.852, 4.88, (1.65844, 50.9)),
        (-37.961, 0.15, None),
        (89.242, 3.2, (1.51823, 58.9)),
        (-216.254, 0.15, None),  # 35
        (52.135, 7.0, (1.51633, 64.1)),
        (-36.253, 1.8, (1.834, 37.2)),
        (295.41, 35.2, None),
        (72.117, 5.88, (1.48749, 70.2)),
        (-46.317, 1.67, None),  # 40
        (-105.708, 1.8, (1.83481, 42.7)),
        (24.494, 8.0, (1.51742, 52.4)),
        (-49.178, 0.5, None),
        (260.406, 6.93, (1.48749, 70.2)),
        (-36.96, 1.8, (1.834, 37.2)),  # 45
        (-175.06, 0.18, None),
        (27.628, 4.9, (1.51633, 64.1)),
        (134.571, 4.5, None),
        (INF, 30.0, (1.60342, 38)),
        (INF, 16.2, (1.51633, 64.2)),  # 50
        (INF, 9.0, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US8767313B2/embodiment-2")
    lens.surfaces.add(index=0, thickness=INF)
    for i, (radius, thickness, glass) in enumerate(table, start=1):
        extra = {}
        if i in ASPHERES:
            conic, *terms = ASPHERES[i]
            extra = {
                "surface_type": "odd_asphere",
                "conic": conic,
                "coefficients": [0.0, 0.0, *terms],  # starts with r^1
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
