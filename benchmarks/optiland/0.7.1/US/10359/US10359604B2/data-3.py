"""US10359604B2/data-3: zoom lens, 22 elements, 22 to 220 mm, f/4 to 8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 23

POSITIONS = {  # focal length, F-number, d15, d22, d23, d25, d30
    1: (22.0, 4.0, 1.0, 41.2, 23.35, 30.29, 12.41),
    2: (70.0, 4.0, 28.91, 13.29, 20.57, 15.46, 30.02),
    3: (220.0, 8.0, 40.47, 1.74, 0.54, 2.07, 63.43),
}

ASPHERES = {  # surface: K, A4, A6, A8
    16: (1622.5, 2.01285e-06, -7.56067e-10, -2.64653e-12),
    25: (0.0, 3.4721e-06, 3.46178e-10, -6.1101e-13),
}  # fmt: skip


def rows(d15, d22, d23, d25, d30):
    """Surfaces 1 to 40: radius, thickness, (index, Abbe number)."""
    return [
        (320.688, 3.2, (1.7725, 49.6)),  # 1
        (47.058, 15.77, None),
        (-86.194, 2.7, (1.7725, 49.6)),
        (217.037, 0.35, None),
        (104.418, 5.74, (1.80809, 22.8)),  # 5
        (-293.318, 1.17, None),
        (-2391.685, 4.66, (1.59522, 67.7)),
        (-93.125, 6.19, None),
        (438.426, 2.1, (1.85478, 24.8)),
        (52.091, 8.55, (1.497, 81.5)),  # 10
        (-154.858, 0.15, None),
        (100.291, 3.66, (1.497, 81.5)),
        (-990.42, 0.15, None),
        (73.462, 6.11, (1.72916, 54.7)),
        (-240.712, d15, None),  # 15
        (-1719.627, 1.4, (1.883, 40.8)),
        (29.503, 3.72, None),
        (-554.336, 1.2, (1.59522, 67.7)),
        (28.294, 4.14, (1.85478, 24.8)),
        (-331.884, 2.87, None),  # 20
        (-39.703, 1.2, (1.76385, 48.5)),
        (395.083, d22, None),
        (INF, d23, None),  # 23: stop
        (47.874, 3.33, (1.59522, 67.7)),
        (106.84, d25, None),  # 25
        (124.439, 4.98, (1.497, 81.5)),
        (-83.475, 0.2, None),
        (114.925, 1.66, (2.00069, 25.5)),
        (59.075, 5.39, (1.497, 81.5)),
        (-102.606, d30, None),  # 30
        (903.823, 1.3, (2.001, 29.1)),
        (55.262, 5.33, None),
        (70.059, 1.3, (1.53172, 48.8)),
        (43.254, 3.27, (1.95906, 17.5)),
        (93.39, 11.99, None),  # 35
        (71.795, 8.06, (1.43875, 94.9)),
        (-68.391, 0.2, None),
        (49.151, 12.71, (1.43875, 94.9)),
        (-37.526, 1.87, (1.883, 40.8)),
        (107.169, 50.74, None),  # 40
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd):
    lens = Optic("US10359604B2/data-3")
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
