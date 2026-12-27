"""US12748289B2/example-2: zoom lens, 12 elements, 36.066 to 67.931 mm, f/4.84 to 5.77. Optiland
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

POSITIONS = {  # focal length, F-number, d9, d17, d21
    1: (36.066, 4.84, 22.619, 2.062, 4.882),
    2: (49.461, 5.3, 10.563, 3.337, 13.563),
    3: (67.931, 5.77, 1.47, 4.883, 24.954),
}

ASPHERES = {  # surface: K, A4, A5, ... A10
    13: (0.0, 1.2894697e-04, -1.9157405e-06, -5.4548703e-07, 9.9605706e-08, -1.5444211e-08, 1.0067884e-09, -2.585455e-11),
    14: (0.0, 1.6815912e-04, -3.987921e-06, 3.8433489e-07, -9.0228037e-08, 8.5412426e-09, -5.0227346e-10, 7.2931536e-12),
}  # fmt: skip


def rows(d9, d17, d21):
    """Surfaces 1 to 25: radius, thickness, (index, Abbe number)."""
    return [
        (41.01322, 1.85, (1.74, 28.3)),  # 1
        (24.32746, 3.829, None),
        (54.22078, 1.5, (1.58313, 59.37)),
        (20.93596, 5.878, None),
        (-371.47191, 1.01, (1.51742, 52.43)),  # 5
        (21.26359, 5.68, (1.91082, 35.25)),
        (201.03756, 3.078, None),
        (-59.57656, 1.029, (1.48749, 70.44)),
        (-193.21632, d9, None),
        (INF, 1.292, None),  # 10: stop
        (18.56917, 4.933, (1.497, 81.61)),
        (-41.16804, 2.621, None),
        (-20.63867, 1.0, (1.58313, 59.38)),
        (-35.83396, 3.952, None),
        (325.50755, 1.0, (1.744, 44.79)),  # 15
        (19.85611, 5.434, (1.497, 81.61)),
        (-19.33201, d17, None),
        (118.65126, 1.0, (1.48749, 70.44)),
        (29.73613, 14.109, None),
        (-20.52482, 1.5, (1.74, 28.3)),  # 20
        (-39.7167, d21, None),
        (208.75166, 5.125, (1.84666, 23.78)),
        (-135.57356, 18.777, None),
        (INF, 2.85, (1.5168, 64.2)),
        (INF, 1.129, None),  # 25
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd):
    lens = Optic("US12748289B2/example-2")
    lens.surfaces.add(index=0, thickness=INF)
    for i, (radius, thickness, glass) in enumerate(table, start=1):
        extra = {}
        if i in ASPHERES:
            conic, *terms = ASPHERES[i]
            extra = {
                "surface_type": "odd_asphere",
                "conic": conic,
                "coefficients": [0.0, 0.0, 0.0, *terms],  # starts with r^1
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
    # From surface 23, the last one with power, with the plates as thickness / index.
    out[f"bf_{position}"] = paraxial_focus(lens) + (
        sum(t / (glass[0] if glass else 1) for _, t, glass in table[22:-1])
    )
print(json.dumps(out))
