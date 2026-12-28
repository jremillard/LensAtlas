"""US8169711B2/embodiment-1: zoom lens, 12 elements, 4.4 to 76 mm, f/2.87 to 5.16. Optiland 0.7.1.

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
    1: (4.4, 2.87, 38.4, 0.7, 33.95, 8.09, 1.49, 6.62, 6.32, 1.005131),
    2: (12.24, 4.11, 17.57, 17.48, 15.34, 1.5, 8.33, 6.38, 6.95, 1.012077),
    3: (126.0, 5.79, 1.76, 70.12, 1.5, 1.5, 7.24, 20.6, 8.81, 0.992567),
    4: (5.68, 3.18, 34.31, 3.76, 28.34, 5.44, 3.07, 7.4, 5.56, 1.000973),
    5: (26.26, 4.6, 8.39, 37.03, 6.23, 2.32, 11.2, 3.66, 13.36, 0.989843),
    6: (76.0, 5.16, 2.92, 62.97, 1.78, 2.24, 8.59, 9.86, 16.57, 1.015978),
}

ASPHERES = {  # surface: K, A4, A6, A8
    16: (-1.61056, 5.88474e-05, -2.17606e-08, -1.41631e-08),
    17: (106.337, 8.76505e-05, 1.48376e-07, 0.0),
}  # fmt: skip


def rows(d5, d13, d15, d22, d24, d26, d28):
    """Surfaces 1 to 28: radius, thickness, (index, Abbe number)."""
    return [
        (153.057, 1.7, (1.8061, 33.3)),  # 1
        (56.611, 4.8, (1.497, 81.5)),
        (-371.639, 0.2, None),
        (57.012, 3.6, (1.63854, 55.4)),
        (362.533, d5, None),  # 5
        (84.809, 1.0, (1.883, 40.8)),
        (9.4, 2.2, None),
        (19.326, 0.8, (1.883, 40.8)),
        (11.638, 3.1, None),
        (-29.711, 0.7, (1.883, 40.8)),  # 10
        (209.523, 0.2, None),
        (19.736, 2.2, (1.94595, 18)),
        (171.363, d13, None),
        (INF, 0.0, None),  # 14: stop
        (INF, d15, None),  # 15
        (10.92, 3.0, (1.58313, 59.4)),
        (-68.199, 2.9, None),
        (31.202, 0.7, (1.84666, 23.9)),
        (10.431, 0.5, None),
        (18.136, 2.0, (1.48749, 70.2)),  # 20
        (-16.995, 0.3, None),
        (INF, d22, None),
        (50.866, 1.0, (1.48749, 70.2)),
        (16.232, d24, None),
        (16.609, 2.0, (1.48749, 70.2)),  # 25
        (84.51, d26, None),
        (INF, 1.0, (1.51633, 64.1)),
        (INF, d28, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US8169711B2/embodiment-1")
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
