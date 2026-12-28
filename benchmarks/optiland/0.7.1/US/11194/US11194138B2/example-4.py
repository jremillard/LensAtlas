"""US11194138B2/example-4: zoom lens, 20 elements, 10.77 to 20.39 mm, f/2.53 to 2.83. Optiland
0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 15

POSITIONS = {  # focal length, F-number, half field, d14, d23, d29
    1: (10.77, 2.53, 87.64, 67.36, 12.1, 3.0),
    2: (20.39, 2.83, 42.56, 4.76, 12.32, 27.72),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    10: (0.0, 7.56914e-07, 1.91191e-10, -1.36602e-14, 3.98716e-17, -1.39781e-19),
    23: (0.0, 3.50876e-06, -6.28868e-10, -2.40355e-12, 3.48706e-15, -9.82999e-19),
}  # fmt: skip


def rows(d14, d23, d29):
    """Surfaces 1 to 34: radius, thickness, (index, Abbe number)."""
    return [
        (121.007, 3.5, (1.91082, 35.3)),  # 1
        (32.263, 26.06, None),
        (-373.012, 2.1, (1.8515, 40.8)),
        (94.277, 8.61, None),
        (-107.334, 2.0, (1.59522, 67.7)),  # 5
        (64.854, 14.45, (1.883, 40.8)),
        (-78.886, 5.71, None),
        (-45.365, 2.2, (1.59522, 67.7)),
        (116.053, 3.48, None),
        (1432.742, 11.45, (1.7725, 49.6)),  # 10
        (-51.451, 3.88, None),
        (-53.08, 1.8, (1.59522, 67.7)),
        (97.078, 5.25, (1.804, 46.6)),
        (-2237.484, d14, None),
        (INF, 2.0, None),  # 15: stop
        (145.083, 6.25, (1.90366, 31.3)),
        (-38.62, 1.4, (1.8081, 22.8)),
        (363.948, 11.12, None),
        (-69.112, 1.75, (1.804, 46.6)),
        (30.912, 6.35, (1.72825, 28.5)),  # 20
        (-163.245, 1.6, None),
        (35.621, 7.7, (1.497, 81.5)),
        (-100.029, d23, None),
        (-66.247, 1.4, (1.83481, 42.7)),
        (89.24, 10.45, (1.43875, 94.7)),  # 25
        (-36.902, 0.8, None),
        (60.716, 13.6, (1.43875, 94.7)),
        (-27.559, 1.8, (1.883, 40.8)),
        (-51.454, d29, None),
        (-106.874, 1.9, (1.7725, 49.6)),  # 30
        (106.874, 7.6, (1.43875, 94.7)),
        (-60.437, 1.0, None),
        (80.316, 4.15, (1.59349, 67)),
        (552.233, 42.04, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US11194138B2/example-4")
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
