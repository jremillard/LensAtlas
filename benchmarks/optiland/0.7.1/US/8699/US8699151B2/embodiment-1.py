"""US8699151B2/embodiment-1: telephoto lens, 16 elements, 294 mm, f/2.88. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 24
EPD = 294 / 2.88

ASPHERES = {  # surface: conic constant, A4, A6
    17: (-3.34693, 5.79748e-07, 2.89688e-11),
    22: (-1.89878, 0.0, 0.0),
    23: (-1.77787, 0.0, 0.0),
}

ROWS = [  # radius, thickness, (index, Abbe number)
    (209.873, 5.0, (1.5168, 64.2)),  # 1
    (130.945, 0.5, None),
    (100.587, 19.707, (1.497, 81.6)),
    (-407.748, 0.3, None),
    (127.811, 11.535, (1.497, 81.6)),  # 5
    (-3470.036, 2.7, None),
    (-372.417, 4.0, (1.5168, 64.2)),
    (67.774, 3.449, None),
    (85.849, 15.763, (1.497, 81.6)),
    (-303.004, 4.0, (1.8061, 33.3)),  # 10
    (303.004, 0.2, None),
    (102.623, 7.114, (1.84666, 23.8)),
    (406.606, 21.677, None),
    (INF, 12.652, None),
    (345.746, 2.0, (1.84666, 23.8)),  # 15
    (66.823, 29.779, None),
    (92.929, 4.0, (1.58313, 59.5)),
    (1608.056, 5.0, None),
    (84.455, 1.7, (1.90366, 31.3)),
    (29.625, 6.684, (1.48749, 70.4)),  # 20
    (-416.181, 4.395, None),
    (-81.133, 2.0, (1.58313, 59.5)),
    (45.256, 5.783, None),
    (INF, 8.748, None),  # 24: stop
    (120.487, 1.9, (1.84666, 23.8)),  # 25
    (36.921, 8.887, (1.8061, 33.3)),
    (-161.596, 16.221, None),
    (258.217, 7.846, (1.80518, 25.5)),
    (-66.637, 6.629, None),
    (-72.972, 1.6, (1.8042, 46.5)),  # 30
    (916.012, 8.232, None),
    (INF, 2.0, (1.5168, 64.2)),
    (INF, 8.0, None),
    (INF, 39.8, None),
    (INF, 2.2, (1.5168, 64.2)),  # 35
    (INF, 1.0, None),
    (INF, 1.0, (1.5168, 64.2)),
    (INF, 1.0, None),
]


def value(x):
    return float(np.ravel(x)[0])


def build():
    lens = Optic("US8699151B2/embodiment-1")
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
