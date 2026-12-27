"""US11899191B2/example-2: zoom lens, 24 elements, 21 to 80.57 mm, f/1.51. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 22

POSITIONS = {  # focal length, F-number, d14, d21, d22, d27
    1: (21.0, 1.51, 0.95, 12.57, 25.12, 31.13),
    2: (65.01, 1.51, 49.84, 2.33, 14.22, 3.38),
    3: (80.57, 1.51, 54.23, 3.46, 5.69, 6.38),
}

ASPHERES = {  # surface: K, A4, A6, A8
    13: (0.0, -8.18901e-08, -1.90678e-11, 1.42909e-15),
    15: (0.0, 2.01415e-06, -1.2188e-09, 1.66437e-12),
    23: (0.0, -1.06285e-06, 8.18942e-10, -8.94142e-13),
}  # fmt: skip


def rows(d14, d21, d22, d27):
    """Surfaces 1 to 41: radius, thickness, (index, Abbe number)."""
    return [
        (616.916, 5.26, (1.6727, 32.1)),  # 1
        (-611.974, 0.2, None),
        (902.99, 3.0, (1.883, 40.8)),
        (77.552, 28.5, None),
        (-114.06, 2.4, (1.883, 40.8)),  # 5
        (-2333.301, 3.85, (1.85478, 24.8)),
        (-1217.691, 1.99, None),
        (496.893, 10.82, (1.6779, 55.3)),
        (-121.983, 0.3, None),
        (159.534, 2.5, (1.84666, 23.8)),  # 10
        (83.439, 14.72, (1.59522, 67.7)),
        (-347.942, 0.2, None),
        (79.631, 12.48, (1.76385, 48.5)),
        (-5902.728, d14, None),
        (152.792, 1.5, (1.76385, 48.5)),  # 15
        (28.62, 9.43, None),
        (-129.69, 1.5, (1.59522, 67.7)),
        (37.771, 8.2, (1.84666, 23.8)),
        (-1590.048, 5.58, None),
        (-30.852, 1.5, (1.8919, 37.1)),  # 20
        (-60.293, d21, None),
        (INF, d22, None),  # 22: stop
        (-500.0, 3.27, (1.76385, 48.5)),
        (-251.685, 0.2, None),
        (113.225, 7.31, (1.816, 46.6)),  # 25
        (-175.174, 1.5, (1.84666, 23.8)),
        (-276.027, d27, None),
        (133.274, 1.5, (1.95906, 17.5)),
        (41.926, 10.03, (1.43875, 94.9)),
        (-202.725, 0.19, None),  # 30
        (2390.124, 1.81, (2.001, 29.1)),
        (-593.662, 0.2, None),
        (50.542, 10.22, (1.89286, 20.4)),
        (-112.105, 1.3, (1.755, 52.3)),
        (-1072.603, 7.6, None),  # 35
        (261.912, 1.3, (1.84666, 23.8)),
        (24.084, 5.05, (1.755, 52.3)),
        (35.09, 2.92, None),
        (69.779, 9.63, (1.883, 40.8)),
        (-35.412, 1.3, (1.84666, 23.8)),  # 40
        (-246.393, 39.0, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd):
    lens = Optic("US11899191B2/example-2")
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
    lens.wavelengths.add(WAVELENGTH, is_primary=True)
    return lens


def paraxial_focus(lens):
    """Distance from the last surface of the table, for light parallel to the axis."""
    y, u = lens.paraxial.marginal_ray()
    return -value(y[-2]) / value(u[-2])


out = {}
for position, (focal, f_number, *spaces) in POSITIONS.items():
    table = rows(*spaces)
    lens = build(table, focal / f_number)
    out[f"f_{position}"] = value(lens.paraxial.f2())
    out[f"bf_{position}"] = paraxial_focus(lens)
print(json.dumps(out))
