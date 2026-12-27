"""US10120173B2/embodiment-3: zoom lens, 18 elements, 10.78 to 210.2 mm, f/4.12 to 4.84. Optiland
0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 16

POSITIONS = {  # focal length, F-number, half field, d7, d13, d15, d25, d28
    1: (10.78, 4.12, 35.6, 0.93, 9.31, 36.57, 1.39, 19.47),
    2: (53.6, 4.63, None, 25.46, 9.29, 12.07, 15.45, 5.41),
    3: (210.2, 4.84, None, 35.97, 8.57, 2.27, 13.21, 7.65),
}

ASPHERES = {  # surface: K, A4, A6, A8
    10: (-1.4268, -3.03718e-05, 1.69961e-08, -3.62871e-10),
    11: (4.43821, -4.70125e-05, 1.11725e-07, -2.43024e-10),
    17: (-0.679097, 7.72525e-06, 6.08844e-08, 4.12175e-10),
    18: (-748.65, 4.91668e-05, -5.77852e-08, -1.55308e-11),
}  # fmt: skip


def rows(d7, d13, d15, d25, d28):
    """Surfaces 1 to 35: radius, thickness, (index, Abbe number)."""
    return [
        (190.498, 2.01, (1.834, 37.2)),  # 1
        (48.074, 9.76, (1.497, 81.5)),
        (-275.908, 0.17, None),
        (49.204, 6.3, (1.53775, 74.7)),
        (929.826, 0.17, None),  # 5
        (43.68, 4.4, (1.55332, 71.7)),
        (127.333, d7, None),
        (232.205, 0.82, (2.001, 29.1)),
        (12.212, 5.97, None),
        (-23.519, 0.67, (1.75501, 51.2)),  # 10
        (43.83, 0.6, None),
        (37.196, 3.52, (1.94595, 18)),
        (-32.398, d13, None),
        (-20.077, 0.6, (1.7725, 49.6)),
        (-278.037, d15, None),  # 15
        (INF, 1.2, None),  # 16: stop
        (12.667, 3.45, (1.58313, 59.4)),
        (-366.921, 0.81, None),
        (18.136, 0.83, (1.95375, 32.3)),
        (11.536, 0.43, None),  # 20
        (13.559, 3.81, (1.43875, 94.9)),
        (-34.811, 0.17, None),
        (35.42, 0.63, (1.883, 40.8)),
        (9.937, 3.61, (1.51742, 52.4)),
        (-97.438, d25, None),  # 25
        (45.205, 1.2, (1.92286, 18.9)),
        (-51.299, 0.6, (1.95375, 32.3)),
        (15.586, d28, None),
        (179.006, 2.98, (1.51742, 52.4)),
        (-11.229, 0.6, (1.8515, 40.8)),  # 30
        (77.139, 0.17, None),
        (30.328, 3.29, (1.53172, 48.8)),
        (-17.932, 10.59, None),
        (INF, 2.0, (1.51633, 64.1)),
        (INF, 1.0, None),  # 35
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US10120173B2/embodiment-3")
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
    lens = build(table, focal / f_number, angle or 0.0)
    out[f"f_{position}"] = value(lens.paraxial.f2())
    # From surface 33, the last one with power, with the plates as thickness / index.
    out[f"bf_{position}"] = paraxial_focus(lens) + (
        sum(t / (glass[0] if glass else 1) for _, t, glass in table[32:-1])
    )
    if angle:
        out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))
