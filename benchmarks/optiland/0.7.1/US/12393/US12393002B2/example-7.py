"""US12393002B2/example-7: zoom lens, 17 elements, 11.33 to 23.3 mm, f/4.08 to 4.12. Optiland
0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 18

POSITIONS = {  # focal length, F-number, half field, d10, d26, d28, d32
    1: (11.33, 4.08, 52.93, 31.65, 1.4, 8.34, 16.69),
    2: (16.77, 4.08, None, 14.8, 1.53, 9.17, 22.62),
    3: (23.3, 4.12, None, 3.48, 2.5, 9.32, 28.39),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    3: (0.0, 7.28829e-05, -3.12387e-07, 1.01671e-09, -2.11222e-12, 2.79184e-15, -1.84122e-18),
    4: (-0.55694, 8.13645e-05, -2.68703e-07, -1.48487e-10, 4.9439e-12, -1.70106e-14, 1.6871e-17),
    25: (0.0, -2.30258e-05, -6.54896e-08, 1.46618e-10, -1.94958e-12, 6.26213e-15, 0.0),
    30: (0.0, 4.62125e-05, 1.3724e-08, 4.45799e-10, -4.841e-12, 1.52924e-14, 0.0),
}  # fmt: skip


def rows(d10, d26, d28, d32):
    """Surfaces 1 to 32: radius, thickness, (index, Abbe number)."""
    return [
        (45.081, 2.1, (1.76385, 48.5)),  # 1
        (20.763, 7.83, None),
        (39.376, 2.6, (1.58313, 59.4)),
        (19.086, 12.09, None),
        (-149.535, 1.3, (1.497, 81.5)),  # 5
        (42.685, 3.55, None),
        (-195.828, 1.2, (1.43875, 94.7)),
        (27.111, 1.08, None),
        (34.838, 4.66, (1.72047, 34.7)),
        (-508.78, d10, None),  # 10
        (INF, 0.5, None),
        (22.1, 0.9, (1.883, 40.8)),
        (13.09, 5.48, (1.51633, 64.1)),
        (-22.254, 1.47, None),
        (-21.928, 0.7, (1.83481, 42.7)),  # 15
        (20.583, 3.0, (2.00069, 25.5)),
        (-124.353, 1.0, None),
        (INF, 2.22, None),  # 18: stop
        (28.757, 0.8, (2.0509, 26.9)),
        (16.081, 6.47, (1.497, 81.5)),  # 20
        (-17.564, 0.8, (1.755, 52.3)),
        (167.455, 0.15, None),
        (29.244, 5.87, (1.43875, 94.7)),
        (-25.744, 0.15, None),
        (31.191, 6.27, (1.497, 81.5)),  # 25
        (-27.179, d26, None),
        (29.696, 0.75, (1.72916, 54.7)),
        (17.581, d28, None),
        (-23.901, 1.5, (1.854, 40.4)),
        (280.595, 0.26, None),  # 30
        (36.229, 2.49, (1.72825, 28.5)),
        (118.225, d32, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US12393002B2/example-7")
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
    out[f"bf_{position}"] = paraxial_focus(lens)
    if angle:
        out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))
