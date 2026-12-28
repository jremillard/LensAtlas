"""US8149516B2/embodiment-6: zoom lens, 37 elements, 14 to 259 mm, f/3.08 to 3.6. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 37

POSITIONS = {  # focal length, F-number, half field, d17, d26, d36, d65
    1: (14.0, 3.08, 21.45, 5.08, 150.47, 2.15, 9.981421),
    2: (60.85, 3.08, 5.16, 79.08, 62.77, 15.84, 10.082524),
    3: (259.0, 3.6, 1.22, 112.22, 4.53, 40.95, 10.017792),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    28: (0.0, 2.32112e-07, 2.35378e-10, -2.9886e-13, 1.74212e-16),
}  # fmt: skip


def rows(d17, d26, d36, d65):
    """Surfaces 1 to 65: radius, thickness, (index, Abbe number)."""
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
        (INF, 3.42, None),  # 37: stop
        (-62.203, 1.5, (1.72916, 54.7)),
        (31.28, 4.15, (1.84666, 23.8)),
        (69.539, 6.25, None),  # 40
        (-137.024, 3.4, (1.64769, 33.8)),
        (-46.103, 1.27, None),
        (21.503, 9.57, (1.497, 81.5)),
        (-232.924, 0.31, (1.63555, 22.7)),
        (67.742, 1.2, (1.883, 40.8)),  # 45
        (36.89, 2.98, None),
        (-88.064, 2.38, (1.64769, 33.8)),
        (-49.609, 2.22, None),
        (-154.835, 0.9, (1.883, 40.8)),
        (14.723, 3.9, (1.80809, 22.8)),  # 50
        (29.544, 6.12, None),
        (-136.178, 1.8, (1.755, 52.3)),
        (31.568, 11.4, (1.51742, 52.4)),
        (-37.747, 0.2, None),
        (106.019, 1.8, (1.834, 37.2)),  # 55
        (28.947, 9.43, (1.48749, 70.2)),
        (-97.992, 0.2, None),
        (65.396, 9.02, (1.497, 81.5)),
        (-36.604, 1.8, (1.80518, 25.4)),
        (320.393, 0.5, None),  # 60
        (128.411, 1.98, (1.69591, 17.7)),
        (-364.984, 6.88, (1.48749, 70.2)),
        (-33.582, 5.0, None),
        (INF, 50.0, (1.51633, 64.2)),
        (INF, d65, None),  # 65
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US8149516B2/embodiment-6")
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
    # From surface 63, the last one with power, with the plates as thickness / index.
    out[f"bf_{position}"] = paraxial_focus(lens) + (
        sum(t / (glass[0] if glass else 1) for _, t, glass in table[62:-1])
    )
    out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))
