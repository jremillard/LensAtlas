"""US20130033768A1/embodiment-2: camera lens, 8 elements, 23.28 mm, f/1.85. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 7
EPD = 23.28 / 1.85

ASPHERES = {  # surface: conic constant, A4, A6, A8, A10
    4: (0.0, -3.65895e-05, -2.02766e-07, 1.66758e-10, -6.21785e-12),
    11: (0.0, -1.28119e-05, 2.85341e-08, 0.0, 0.0),
    12: (0.0, 2.49503e-05, -3.18958e-08, 2.80615e-10, -6.64956e-13),
}

ROWS = [  # radius, thickness, (index, Abbe number)
    (52.254, 1.0, (1.487, 70.44)),  # 1
    (13.715, 5.495, None),
    (25.387, 1.0, (1.589, 61.25)),
    (14.61, 3.0, None),
    (18.86, 4.197, (1.835, 42.72)),  # 5
    (1119.73, 9.292, None),
    (INF, 4.238, None),  # 7: stop
    (-11.656, 1.0, (1.755, 27.53)),
    (45.55, 4.655, (1.618, 63.4)),
    (-16.688, 0.4, None),  # 10
    (31.808, 5.0, (1.801, 45.45)),
    (-26.041, 1.005, None),
    (138.976, 1.0, (1.697, 55.46)),
    (20.701, 7.603, None),
    (344.293, 3.74, (1.618, 63.4)),  # 15
    (-33.618, 22.374, None),
]


def value(x):
    return float(np.ravel(x)[0])


def build():
    lens = Optic("US20130033768A1/embodiment-2")
    lens.surfaces.add(index=0, thickness=INF)
    for i, (radius, thickness, glass) in enumerate(ROWS, start=1):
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
    lens.surfaces.add(index=len(ROWS) + 1)
    lens.set_aperture("EPD", EPD)
    lens.fields.set_type("angle")
    lens.fields.add(y=0)
    lens.wavelengths.add(WAVELENGTH, is_primary=True)
    return lens


def paraxial_focus(lens):
    """Distance from the last surface of the table, for light parallel to the axis."""
    y, u = lens.paraxial.marginal_ray()
    return -value(y[-2]) / value(u[-2])


lens = build()
out = {"f": value(lens.paraxial.f2())}
out["bf"] = paraxial_focus(lens)
print(json.dumps(out))
