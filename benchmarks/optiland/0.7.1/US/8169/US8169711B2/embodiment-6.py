"""US8169711B2/embodiment-6: zoom lens, 12 elements, 4.4 to 75.16 mm, f/2.5 to 6.09. Optiland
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

POSITIONS = {  # focal length, F-number, half field, d5, d13, d15, d22, d24, d26, d28
    1: (4.4, 2.5, 38.39, 0.7, 34.9, 15.8, 2.09, 4.38, 8.07, 0.99596),
    2: (13.59, 4.42, 15.92, 26.13, 13.12, 6.33, 2.71, 9.36, 13.83, 1.007316),
    3: (150.0, 7.51, 1.48, 101.56, 1.49, 1.49, 19.52, 21.14, 10.53, 1.001797),
    4: (5.81, 2.98, 33.72, 4.61, 28.16, 12.3, 1.65, 7.01, 8.57, 1.00616),
    5: (33.76, 5.37, 6.55, 59.19, 4.13, 5.07, 6.85, 8.23, 21.02, 1.013195),
    6: (75.16, 6.09, 2.95, 86.41, 1.49, 3.62, 13.68, 10.78, 20.83, 0.998148),
}

ASPHERES = {  # surface: K, A4, A6, A8
    16: (-1.30931, 3.7064e-05, 2.68934e-08, -1.2239e-09),
    17: (57.6692, 3.67189e-05, 0.0, 0.0),
}  # fmt: skip


def rows(d5, d13, d15, d22, d24, d26, d28):
    """Surfaces 1 to 28: radius, thickness, (index, Abbe number)."""
    return [
        (340.091, 1.7, (1.8061, 33.3)),  # 1
        (84.993, 4.0, (1.497, 81.5)),
        (-381.518, 0.2, None),
        (71.329, 3.2, (1.7725, 49.6)),
        (202.443, d5, None),  # 5
        (29.162, 1.0, (1.883, 40.8)),
        (9.781, 2.6, None),
        (21.139, 0.8, (1.883, 40.8)),
        (12.616, 3.5, None),
        (-32.545, 0.7, (1.883, 40.8)),  # 10
        (78.404, 0.2, None),
        (23.282, 2.2, (1.94595, 18)),
        (1165.084, d13, None),
        (INF, 0.0, None),  # 14: stop
        (INF, d15, None),  # 15
        (10.449, 3.0, (1.58313, 59.4)),
        (-78.459, 2.21, None),
        (32.505, 0.7, (1.84666, 23.9)),
        (11.179, 0.7, None),
        (25.703, 2.0, (1.48749, 70.2)),  # 20
        (-22.67, 0.3, None),
        (INF, d22, None),
        (16.271, 1.0, (1.48749, 70.2)),
        (10.044, d24, None),
        (13.957, 2.0, (1.48749, 70.2)),  # 25
        (38.035, d26, None),
        (INF, 1.0, (1.51633, 64.1)),
        (INF, d28, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US8169711B2/embodiment-6")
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
    # From surface 26, the last one with power, with the plates as thickness / index.
    out[f"bf_{position}"] = paraxial_focus(lens) + (
        sum(t / (glass[0] if glass else 1) for _, t, glass in table[25:-1])
    )
    out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))
