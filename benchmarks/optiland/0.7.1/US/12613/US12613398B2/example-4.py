"""US12613398B2/example-4: zoom lens, 26 elements, 28 to 504 mm, f/2.8 to 5. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 32

POSITIONS = {  # focal length, F-number, half field, d15, d24, d27, d31
    1: (28.0, 2.8, 11.11, 1.37, 55.93, 18.15, 1.02),
    2: (119.0, 2.8, 2.65, 45.03, 7.96, 22.57, 0.91),
    3: (504.0, 5.0, 0.63, 62.79, 10.14, 0.96, 2.59),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    29: (0.0, 1.70742e-06, -1.9749e-10, -2.67824e-12, -5.56268e-16),
}  # fmt: skip


def rows(d15, d24, d27, d31):
    """Surfaces 1 to 49: radius, thickness, (index, Abbe number)."""
    return [
        (158.379, 7.68, (1.48749, 70.2)),  # 1
        (458.815, 0.2, None),
        (86.587, 16.71, (1.43387, 95.1)),
        (1355.412, 10.36, None),
        (91.18, 2.8, (1.6516, 58.5)),  # 5
        (55.979, 14.88, (1.43875, 94.7)),
        (295.47, 4.88, None),
        (-1256.109, 2.5, (1.755, 52.3)),
        (67.535, 15.01, None),
        (92.766, 7.82, (1.43387, 95.1)),  # 10
        (-1027.597, 0.2, None),
        (72.469, 7.08, (1.43387, 95.1)),
        (379.015, 2.61, None),
        (256.634, 2.5, (1.6516, 58.5)),
        (161.847, d15, None),  # 15
        (128.039, 0.9, (1.75106, 43.1)),
        (18.527, 4.24, None),
        (715.19, 6.11, (1.673, 38.3)),
        (-15.449, 0.8, (1.618, 63.3)),
        (32.797, 0.47, None),  # 20
        (21.236, 3.83, (1.6134, 44.3)),
        (11750.378, 1.47, None),
        (-36.384, 0.8, (1.53775, 74.7)),
        (78.28, d24, None),
        (-40.901, 0.8, (1.717, 47.9)),  # 25
        (37.675, 2.22, (1.84666, 23.8)),
        (157.725, d27, None),
        (47.475, 5.76, (1.59522, 67.7)),
        (-63.719, 0.1, None),
        (3661.19, 3.52, (1.43875, 94.7)),  # 30
        (-48.534, d31, None),
        (INF, 0.5, None),  # 32: stop
        (68.799, 5.72, (1.43875, 94.7)),
        (-27.34, 0.9, (1.8061, 40.9)),
        (175.669, 34.75, None),  # 35
        (23.294, 4.96, (1.43875, 94.7)),
        (-112.299, 0.48, None),
        (317.277, 0.8, (1.6516, 58.5)),
        (13.854, 3.87, (1.60342, 38)),
        (32.788, 10.45, None),  # 40
        (79.696, 0.8, (1.95375, 32.3)),
        (122.63, 1.85, (1.56732, 42.8)),
        (-179.894, 0.21, None),
        (68.195, 3.68, (1.54072, 47.2)),
        (-21.636, 0.8, (1.8592, 33)),  # 45
        (-193.01, 5.0, None),
        (INF, 33.0, (1.60859, 46.4)),
        (INF, 13.2, (1.5168, 64.2)),
        (INF, 7.4, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US12613398B2/example-4")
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
