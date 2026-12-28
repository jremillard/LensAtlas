"""US8908284B2/embodiment-5: zoom lens, 17 elements, 16.48 to 117.7 mm, f/3.6 to 5.88. Optiland
0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 20

POSITIONS = {  # focal length, F-number, half field, d5, d13, d15, d17, d23, d26, d32, d36
    1: (16.48, 3.6, 39.65, 1.2, 24.31, 5.93, 1.13, 2.91, 6.69, 12.62, 0.482979),
    2: (52.2, 5.3, 14.67, 23.82, 6.42, 5.77, 1.3, 5.55, 4.05, 32.05, 0.471187),
    3: (117.7, 5.88, 6.62, 45.95, 0.77, 6.61, 0.46, 7.03, 2.57, 39.74, 0.407835),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    18: (0.0, -2.38371e-05, -1.55058e-08, -8.26915e-12, 0.0),
    31: (0.0, 5.74384e-06, 1.3356e-08, 4.2198e-09, -5.89399e-12),
}  # fmt: skip


def rows(d5, d13, d15, d17, d23, d26, d32, d36):
    """Surfaces 1 to 36: radius, thickness, (index, Abbe number)."""
    return [
        (83.261, 2.0, (1.8061, 33.3)),  # 1
        (45.157, 7.22, (1.497, 81.5)),
        (209.461, 0.15, None),
        (51.577, 6.21, (1.60311, 60.6)),
        (353.164, d5, None),  # 5
        (215.87, 1.2, (1.83481, 42.7)),
        (13.858, 6.67, None),
        (-41.872, 0.9, (1.83481, 42.7)),
        (47.845, 0.32, None),
        (31.431, 4.86, (1.84666, 23.8)),  # 10
        (-33.545, 0.15, None),
        (-41.185, 0.85, (1.883, 40.8)),
        (226.151, d13, None),
        (49.049, 1.49, (1.83481, 42.7)),
        (-179.433, d15, None),  # 15
        (-57.49, 0.8, (1.8, 29.8)),
        (110.958, d17, None),
        (20.775, 3.4, (1.58313, 59.4)),
        (-151.68, 1.5, None),
        (INF, 1.5, None),  # 20: stop
        (19.671, 0.9, (1.84666, 23.8)),
        (12.986, 4.35, (1.48749, 70.2)),
        (-55.87, d23, None),
        (131.2, 0.7, (1.90366, 31.3)),
        (11.155, 2.15, (1.84666, 23.8)),  # 25
        (29.632, d26, None),
        (20.432, 2.98, (1.57099, 50.8)),
        (-106.631, 1.44, None),
        (-18.761, 3.42, (1.68893, 31.1)),
        (-12.469, 0.93, None),  # 30
        (-10.856, 1.4, (1.85135, 40.1)),
        (-34.555, d32, None),
        (INF, 1.21, (1.51633, 64.1)),
        (INF, 1.1, None),
        (INF, 0.5, (1.51633, 64.1)),  # 35
        (INF, d36, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US8908284B2/embodiment-5")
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
