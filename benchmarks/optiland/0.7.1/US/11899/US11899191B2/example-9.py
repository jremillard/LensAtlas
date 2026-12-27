"""US11899191B2/example-9: zoom lens, 26 elements, 40 to 80.01 mm, f/1.4. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 22

POSITIONS = {  # focal length, F-number, d14, d21, d25, d30
    1: (40.0, 1.4, 7.84, 17.77, 9.36, 28.43),
    2: (73.07, 1.4, 46.02, 3.14, 5.96, 8.28),
    3: (80.01, 1.4, 50.7, 2.66, 4.57, 5.48),
}

ASPHERES = {  # surface: K, A4, A6, A8
    8: (0.0, 1.63015e-08, 1.82004e-11, -6.1067e-15),
    26: (0.0, -1.15351e-06, 1.34077e-10, -7.01868e-16),
}  # fmt: skip


def rows(d14, d21, d25, d30):
    """Surfaces 1 to 44: radius, thickness, (index, Abbe number)."""
    return [
        (144.013, 14.68, (1.68893, 31.1)),  # 1
        (-654.609, 0.2, None),
        (332.074, 3.0, (1.883, 40.8)),
        (87.465, 30.02, None),
        (-93.121, 2.4, (1.883, 40.8)),  # 5
        (611.837, 1.65, (1.85478, 24.8)),
        (1223.551, 3.86, None),
        (-337.831, 6.04, (1.6779, 55.3)),
        (-86.977, 0.3, None),
        (644.044, 2.5, (1.84666, 23.8)),  # 10
        (127.91, 9.49, (1.59522, 67.7)),
        (-135.094, 0.2, None),
        (69.484, 7.55, (1.76385, 48.5)),
        (185.617, d14, None),
        (122.529, 1.5, (1.76385, 48.5)),  # 15
        (78.275, 2.96, None),
        (4899.347, 1.5, (1.53775, 74.7)),
        (35.984, 6.88, (1.84666, 23.8)),
        (82.811, 4.19, None),
        (-99.464, 1.5, (1.883, 40.8)),  # 20
        (142.804, d21, None),
        (INF, 3.0, None),  # 22: stop
        (-80.056, 4.94, (1.85896, 22.7)),
        (-35.171, 1.5, (1.801, 35)),
        (249.621, d25, None),  # 25
        (134.019, 7.26, (1.76385, 48.5)),
        (-83.838, 0.2, None),
        (64.113, 12.28, (1.816, 46.6)),
        (-74.585, 1.5, (1.7888, 28.4)),
        (67.589, d30, None),  # 30
        (-445.951, 1.5, (1.89286, 20.4)),
        (57.168, 8.16, (1.43875, 94.9)),
        (-132.292, 0.2, None),
        (104.661, 4.32, (2.001, 29.1)),
        (-619.261, 0.2, None),  # 35
        (49.21, 10.26, (1.89286, 20.4)),
        (-88.916, 1.3, (1.79952, 42.2)),
        (-590.774, 0.55, None),
        (-495.404, 1.3, (1.85478, 24.8)),
        (23.014, 6.77, (1.816, 46.6)),  # 40
        (36.173, 2.75, None),
        (68.627, 6.25, (1.816, 46.6)),
        (-79.753, 1.3, (1.85478, 24.8)),
        (-246.393, 39.0, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd):
    lens = Optic("US11899191B2/example-9")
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
