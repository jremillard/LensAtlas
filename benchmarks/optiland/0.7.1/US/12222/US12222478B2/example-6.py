"""US12222478B2/example-6: zoom lens, 13 elements, 24.72 to 67.898 mm, f/4.07 to 4.08. Optiland
0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 10

POSITIONS = {  # focal length, F-number, half field, d3, d9, d18, d22, d24
    1: (24.72, 4.074, 42.419, 2.143, 24.905, 8.153, 10.307, 24.245512),
    2: (50.011, 4.107, None, 14.848, 6.054, 5.745, 4.557, 49.372864),
    3: (67.898, 4.075, None, 31.406, 3.035, 6.556, 2.0, 55.722436),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    5: (-1.0, 2.68e-05, 3.48e-08, 1.69e-10, 0.0),
    11: (0.0, -9.83e-07, -4.69e-09, 2.28e-10, -1.34e-12),
    22: (0.0, 2.57e-05, -7.85e-09, 1.82e-10, -5.72e-13),
    24: (0.0, -2.86e-06, 3.1e-08, -9.24e-11, 2.91e-13),
}  # fmt: skip


def rows(d3, d9, d18, d22, d24):
    """Surfaces 1 to 24: radius, thickness, (index, Abbe number)."""
    return [
        (79.3804, 2.15, (1.84666, 23.8)),  # 1
        (51.0239, 8.034, (1.755, 52.33)),
        (1073.0506, d3, None),
        (-787.3972, 1.8, (1.6555, 46.34)),
        (15.0217, 8.908, None),  # 5
        (-58.2629, 1.35, (1.49782, 82.57)),
        (54.0663, 0.1, None),
        (30.9944, 4.65, (1.77396, 24.31)),
        (194.9002, d9, None),
        (INF, 1.5, None),  # 10: stop
        (32.883, 3.765, (1.68348, 54.8)),
        (-482.1664, 0.102, None),
        (20.1278, 4.081, (1.59319, 67.9)),
        (-99.8071, 1.5, (1.76634, 38.61)),
        (25.2726, 0.342, None),  # 15
        (34.2431, 2.0, (1.95375, 32.33)),
        (14.9781, 3.842, (1.56992, 38.72)),
        (73.9677, d18, None),
        (-17.5013, 0.9, (1.80415, 28.31)),
        (-23.0918, 0.1, None),  # 20
        (77.9183, 6.224, (1.59201, 67.02)),
        (-22.6283, d22, None),
        (-344.2128, 0.9, (1.63563, 48.44)),
        (92.9546, d24, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US12222478B2/example-6")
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
