"""US10095010B2/embodiment-7: zoom lens, 18 elements, 8.55 to 124.4 mm, f/2.85 to 4.6. Optiland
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

POSITIONS = {  # focal length, F-number, half field, d7, d9, d15, d16, d25, d28
    1: (8.55, 2.85, 37.02, 1.19, 4.63, 34.47, 15.44, 1.89, 16.85),
    2: (51.17, 4.1, 8.24, 24.42, 4.1, 11.78, 0.96, 15.28, 17.94),
    3: (124.4, 4.6, 3.41, 34.37, 4.58, 1.33, 1.6, 16.61, 15.97),
}

ASPHERES = {  # surface: K, A4, A6, A8
    10: (0.0, -5.53243e-05, 1.26334e-07, -2.7748e-10),
    11: (0.0, -9.06653e-05, 2.16446e-07, -2.42033e-10),
    17: (0.0, -1.19873e-05, -4.62399e-08, 1.65891e-10),
    18: (0.0, 1.98778e-05, -6.34399e-08, 3.26625e-10),
}  # fmt: skip


def rows(d7, d9, d15, d16, d25, d28):
    """Surfaces 1 to 35: radius, thickness, (index, Abbe number)."""
    return [
        (240.713, 1.73, (1.9165, 31.6)),  # 1
        (48.058, 6.58, (1.497, 81.5)),
        (-246.255, 0.15, None),
        (64.354, 2.96, (1.497, 81.5)),
        (469.898, 0.13, None),  # 5
        (45.952, 3.46, (1.76385, 48.5)),
        (309.726, d7, None),
        (-342.04, 0.86, (1.83481, 42.7)),
        (12.458, d9, None),
        (-50.637, 0.95, (1.58313, 59.4)),  # 10
        (22.44, 3.26, None),
        (-16.993, 0.8, (1.43875, 94.9)),
        (-39.77, 0.2, None),
        (77.241, 1.66, (1.92286, 18.9)),
        (-71.793, d15, None),  # 15
        (INF, d16, None),  # 16: stop
        (18.102, 5.2, (1.58313, 59.4)),
        (-74.367, 3.77, None),
        (-234.951, 0.7, (1.834, 37.2)),
        (21.418, 0.5, None),  # 20
        (31.249, 3.24, (1.43875, 94.9)),
        (-27.334, 0.8, None),
        (19.127, 0.58, (1.95375, 32.3)),
        (13.665, 4.37, (1.48749, 70.2)),
        (-68.8, d25, None),  # 25
        (-183.788, 2.07, (1.84666, 23.8)),
        (-18.352, 0.58, (1.7859, 44.2)),
        (21.968, d28, None),
        (85.026, 4.86, (1.48749, 70.2)),
        (-16.784, 0.77, (2.00069, 25.5)),  # 30
        (-35.612, 0.17, None),
        (35.25, 4.1, (1.48749, 70.2)),
        (-36.01, 6.42, None),
        (INF, 1.5, (1.51633, 64.1)),
        (INF, 6.84, None),  # 35
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US10095010B2/embodiment-7")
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
    # From surface 33, the last one with power, with the plates as thickness / index.
    out[f"bf_{position}"] = paraxial_focus(lens) + (
        sum(t / (glass[0] if glass else 1) for _, t, glass in table[32:-1])
    )
    out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))
