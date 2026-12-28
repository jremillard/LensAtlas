"""US8149516B2/embodiment-1: zoom lens, 33 elements, 7.2 to 133.2 mm, f/1.54 to 1.85. Optiland
0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 37

POSITIONS = {  # focal length, F-number, half field, d17, d26, d36, d58
    1: (7.2, 1.54, 37.38, 5.08, 150.47, 2.15, 9.991125),
    2: (31.29, 1.54, 9.97, 79.08, 62.77, 15.84, 10.017858),
    3: (133.2, 1.85, 2.36, 112.22, 4.53, 40.95, 10.000744),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    28: (0.0, 2.32112e-07, 2.35378e-10, -2.9886e-13, 1.74212e-16),
}  # fmt: skip


def rows(d17, d26, d36, d58):
    """Surfaces 1 to 58: radius, thickness, (index, Abbe number)."""
    return [
        (335.346, 4.7, (1.7725, 49.6)),  # 1
        (100.786, 37.33, None),
        (-190.279, 4.5, (1.7725, 49.6)),
        (3222.942, 0.15, None),
        (251.152, 10.21, (1.71736, 29.5)),  # 5
        (1141.804, 7.82, None),
        (-1097.861, 15.33, (1.497, 81.5)),
        (-157.636, 0.2, None),
        (16423.763, 4.4, (1.80518, 25.4)),
        (240.582, 13.15, (1.497, 81.5)),  # 10
        (-568.448, 37.36, None),
        (564.34, 17.16, (1.43387, 95.1)),
        (-171.752, 0.15, None),
        (195.384, 12.55, (1.43387, 95.1)),
        (-2522.933, 0.15, None),  # 15
        (126.181, 8.98, (1.618, 63.3)),
        (227.998, d17, None),
        (84.74, 1.5, (1.883, 40.8)),
        (47.202, 6.0, None),
        (-175.089, 1.5, (1.7725, 49.6)),  # 20
        (125.63, 5.65, None),
        (-52.258, 1.5, (1.7725, 49.6)),
        (1040.028, 8.71, (1.80809, 22.8)),
        (-38.455, 0.66, None),
        (-36.242, 1.5, (1.816, 46.6)),  # 25
        (-249.875, d26, None),
        (-758.136, 5.45, (1.618, 63.3)),
        (-99.462, 0.2, None),
        (355.782, 2.5, (1.72047, 34.7)),
        (65.376, 11.59, (1.618, 63.3)),  # 30
        (-144.731, 0.2, None),
        (213.94, 9.07, (1.60311, 60.6)),
        (-87.683, 2.5, (1.84666, 23.9)),
        (-280.74, 0.2, None),
        (128.221, 8.81, (1.62041, 60.3)),  # 35
        (-137.703, d36, None),
        (INF, 3.32, None),  # 37: stop
        (-64.394, 0.31, (1.63555, 22.7)),
        (-244.065, 1.5, (1.72916, 54.7)),
        (28.56, 4.2, (1.84666, 23.8)),  # 40
        (63.574, 6.04, None),
        (-34.299, 1.8, (1.755, 52.3)),
        (62.469, 8.89, (1.7552, 27.5)),
        (-38.575, 23.29, None),
        (-52.454, 1.8, (1.755, 52.3)),  # 45
        (34.314, 11.59, (1.54814, 45.8)),
        (-33.723, 0.2, None),
        (112.278, 1.8, (1.834, 37.2)),
        (27.802, 9.75, (1.48749, 70.2)),
        (-73.147, 0.2, None),  # 50
        (76.722, 8.7, (1.497, 81.5)),
        (-34.565, 1.8, (1.80518, 25.4)),
        (-4665.975, 0.5, None),
        (113.725, 1.88, (1.63555, 22.7)),
        (-882.486, 7.01, (1.48749, 70.2)),  # 55
        (-33.978, 5.0, None),
        (INF, 50.0, (1.51633, 64.2)),
        (INF, d58, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US8149516B2/embodiment-1")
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
    # From surface 56, the last one with power, with the plates as thickness / index.
    out[f"bf_{position}"] = paraxial_focus(lens) + (
        sum(t / (glass[0] if glass else 1) for _, t, glass in table[55:-1])
    )
    out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))
