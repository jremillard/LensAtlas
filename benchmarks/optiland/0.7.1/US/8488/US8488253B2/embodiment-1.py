"""US8488253B2/embodiment-1: zoom lens, 25 elements, 30 to 240 mm, f/2.8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 29

POSITIONS = {  # focal length, F-number, half field, d17, d25, d28, d48
    1: (30.0, 2.8, 27.4, 0.7, 107.72, 2.5, 43.705711),
    2: (60.0, 2.8, 14.53, 48.07, 49.84, 13.01, 43.70922),
    3: (90.0, 2.8, 9.8, 68.46, 25.57, 16.89, 43.700878),
    4: (120.0, 2.8, 7.38, 80.51, 13.22, 17.19, 43.693511),
    5: (240.0, 2.8, 3.71, 102.64, 5.48, 2.8, 43.611665),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    9: (-3.69523, -1.63293e-08, 1.65333e-12, -2.91145e-16, 4.33793e-20, -3.27158e-24),
}  # fmt: skip


def rows(d17, d25, d28, d48):
    """Surfaces 1 to 48: radius, thickness, (index, Abbe number)."""
    return [
        (-2169.523, 9.0, (1.51633, 64.1)),  # 1
        (-314.385, 17.12, None),
        (-1314.817, 3.0, (1.6968, 55.5)),
        (256.027, 16.35, None),
        (-135.45, 3.0, (1.7725, 49.6)),  # 5
        (214.527, 10.0, (1.80809, 22.8)),
        (-4416.376, 2.0, None),
        (265.28, 16.0, (1.60311, 60.6)),
        (-204.953, 0.2, None),
        (470.288, 3.0, (1.84666, 23.8)),  # 10
        (133.708, 0.78, None),
        (140.997, 17.0, (1.43387, 95.1)),
        (-320.05, 0.2, None),
        (182.418, 12.0, (1.5924, 68.3)),
        (-590.022, 0.2, None),  # 15
        (149.424, 8.0, (1.5924, 68.3)),
        (486.995, d17, None),
        (89.717, 1.8, (1.7725, 49.6)),
        (31.533, 10.06, None),
        (-118.868, 1.5, (1.60311, 60.6)),  # 20
        (86.401, 0.15, None),
        (49.488, 6.24, (1.80518, 25.4)),
        (-15259.953, 3.0, None),
        (-68.145, 1.5, (1.7725, 49.6)),
        (-3979.779, d25, None),  # 25
        (-85.815, 1.5, (1.804, 46.6)),
        (321.459, 3.5, (1.92286, 18.9)),
        (-700.345, d28, None),
        (INF, 2.0, None),  # 29: stop
        (1156.972, 4.2, (1.62041, 60.3)),  # 30
        (-118.359, 0.2, None),
        (1169.967, 4.2, (1.62041, 60.3)),
        (-103.147, 0.2, None),
        (135.391, 6.5, (1.43875, 94.9)),
        (-71.283, 1.6, (1.84666, 23.8)),  # 35
        (-253.564, 0.2, None),
        (40.391, 6.5, (1.618, 63.3)),
        (170.242, 30.53, None),
        (-157.35, 1.2, (2.0033, 28.3)),
        (37.528, 0.9, None),  # 40
        (61.846, 3.35, (1.92286, 18.9)),
        (-1434.512, 21.54, None),
        (-23.105, 2.0, (1.90366, 31.3)),
        (-29.181, 0.15, None),
        (-1389.536, 5.0, (1.618, 63.3)),  # 45
        (-51.387, 0.15, None),
        (52.27, 5.0, (1.48749, 70.2)),
        (143.875, d48, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US8488253B2/embodiment-1")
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
