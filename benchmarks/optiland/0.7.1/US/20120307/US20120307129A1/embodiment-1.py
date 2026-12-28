"""US20120307129A1/embodiment-1: zoom lens, 18 elements, 16.48 to 48.5 mm, f/2.89. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 16

POSITIONS = {  # focal length, F-number, d5, d15, d22, d32
    1: (16.48, 2.89, 2.43, 13.35, 7.54, 37.34),
    2: (28.28, 2.89, 14.09, 6.08, 3.11, 47.98),
    3: (48.5, 2.89, 25.76, 1.1, 1, 59.87),
}

ASPHERES = {  # surface: conic constant, A4, A6, A8, A10, A12
    6: (4.4, 2.35559e-05, -6.0351e-08, 3.97207e-10, -1.64571e-12, 0.0),
    27: (0.0, 3.58853e-05, 1.32515e-08, 1.07342e-10, -1.35072e-13, 3.67325e-15),
}


def rows(d5, d15, d22, d32):
    """Surfaces 1 to 32: radius, thickness, (index, Abbe number)."""
    return [
        (546.11, 1.5, (1.84666, 23.7)),  # 1
        (87.316, 6.5, (1.8042, 46.5)),
        (-1328.7, 0.15, None),
        (46.384, 4.98, (1.8042, 46.5)),
        (107.566, d5, None),  # 5
        (94.01, 0.2, (1.5342, 41.7)),
        (50.611, 0.9, (1.91082, 35.2)),
        (14.013, 7.27, None),
        (-37.64, 1.0, (1.883, 40.8)),
        (52.394, 0.3, None),  # 10
        (34.2, 4.5, (1.64769, 33.8)),
        (-34.2, 2.19, None),
        (-16.454, 0.9, (1.7725, 49.6)),
        (126.01, 3.1, (1.84666, 23.8)),
        (-34.252, d15, None),  # 15
        (INF, 1.3, None),  # 16: stop
        (42.385, 4.29, (1.80611, 40.7)),
        (-58.895, 0.2, None),
        (32.06, 3.62, (1.497, 81.6)),
        (341.362, 2.49, None),  # 20
        (-38.864, 1.0, (1.83481, 42.7)),
        (43.518, d22, None),
        (26.197, 7.0, (1.497, 81.6)),
        (-38.11, 0.5, None),
        (-379.68, 2.0, (1.90366, 31.3)),  # 25
        (80.008, 0.3, (1.5342, 41.7)),
        (231.713, 2.45, None),
        (-79.73, 0.9, (1.84666, 23.8)),
        (40, 5.02, (1.497, 81.6)),
        (-49.83, 0.2, None),  # 30
        (122.57, 4.75, (1.62004, 36.3)),
        (-31.834, d32, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd):
    lens = Optic("US20120307129A1/embodiment-1")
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
    lens = build(rows(*spaces), focal / f_number)
    out[f"f_{position}"] = value(lens.paraxial.f2())
    out[f"bf_{position}"] = paraxial_focus(lens)
print(json.dumps(out))
