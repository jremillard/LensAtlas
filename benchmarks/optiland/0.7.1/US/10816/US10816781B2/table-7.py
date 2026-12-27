"""US10816781B2/table-7: zoom lens, 16 elements, 4.43 to 297.466 mm, f/2.61 to 5.86. Optiland
0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 16

POSITIONS = {  # focal length, F-number, d7, d15, d23, d26, d29, d33
    1: (4.43, 2.60507, 0.75, 49.83252, 2.84198, 8.01801, 5.53948, 0.391652),
    2: (35.716, 4.87201, 53.27134, 21.1673, 6.26878, 26.71375, 1.0, 0.413306),
    3: (297.466, 5.85857, 81.00337, 1.0, 18.8277, 20.84323, 0.30769, 0.456721),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    17: (-0.2213, -4.4127e-05, 2.5417e-07, 6.1315e-09, 0.0),
    18: (0.0, 1.2195e-04, -4.0857e-08, 7.2014e-09, -6.1745e-11),
    27: (-35.1326, 1.0673e-04, -3.2846e-06, 5.1727e-08, 0.0),
}  # fmt: skip


def rows(d7, d15, d23, d26, d29, d33):
    """Surfaces 1 to 33: radius, thickness, (index, Abbe number)."""
    return [
        (208.3815, 2.3, (1.8044, 39.61)),  # 1
        (71.5047, 7.7255, (1.437, 95.1)),
        (-765.8864, 0.1, None),
        (74.8004, 6.0964, (1.4978, 82.57)),
        (465.0253, 0.1, None),  # 5
        (86.8705, 5.2, (1.4978, 82.57)),
        (390.6162, d7, None),
        (101.8391, 1.0, (1.788, 47.35)),
        (13.95, 5.7, None),
        (-26.162, 0.8, (1.8348, 42.73)),  # 10
        (19.4555, 0.1, None),
        (19.0787, 3.2308, (1.9229, 20.88)),
        (-66.5101, 1.1878, None),
        (-17.6024, 0.7, (1.6968, 55.52)),
        (-108.509, d15, None),  # 15
        (INF, 0.1, None),  # 16: stop
        (10.401, 3.15, (1.5533, 71.68)),
        (-28.5808, 2.0669, None),
        (-293.1983, 1.0, (1.883, 40.66)),
        (10.3933, 1.5, None),  # 20
        (16.1238, 1.0, (1.7859, 44.17)),
        (34.1322, 3.0, (1.4978, 82.57)),
        (-14.4033, d23, None),
        (743.7882, 1.5, (1.5317, 48.78)),
        (8.1699, 1.0, (1.4978, 82.57)),  # 25
        (16.675, d26, None),
        (28.4599, 2.0005, (1.5891, 61.25)),
        (-20.0, 0.5, (1.7174, 29.57)),
        (-31.8276, d29, None),
        (INF, 0.21, (1.5168, 63.88)),  # 30
        (INF, 0.85, None),
        (INF, 0.5, (1.5168, 63.88)),
        (INF, d33, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd):
    lens = Optic("US10816781B2/table-7")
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
