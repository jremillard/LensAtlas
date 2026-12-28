"""US7944625B2/example-3: camera lens, 13 elements, 24.54 mm, f/1.45. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 17
EPD = 24.54 / 1.45

ASPHERES = {  # surface: conic constant, A4, A6, A8, A10
    4: (0.0, -5.6034e-06, -8.8149e-09, 3.9223e-12, -2.2756e-14),
    23: (0.0, -1.1961e-05, -2.8659e-09, -7.0647e-12, -1.3455e-14),
}

ROWS = [  # radius, thickness, (index, Abbe number)
    (64.588, 2.9, (1.83481, 42.7)),  # 1
    (27.134, 8.59, None),
    (78.633, 3.35, (1.58373, 59)),
    (26.588, 6.91, None),
    (104.899, 5.15, (1.883, 40.8)),  # 5
    (-104.899, 0.89, None),
    (-72.964, 2.1, (1.497, 81.5)),
    (46.394, 5.95, (1.83481, 42.7)),
    (-224.128, 3.78, None),
    (37.165, 6.85, (1.834, 37.2)),  # 10
    (-46.716, 1.5, (1.60342, 38)),
    (19.654, 5.07, None),
    (-76.688, 1.3, (1.65412, 39.7)),
    (76.688, 0.2, None),
    (26.781, 6.55, (1.497, 81.5)),  # 15
    (-64.437, 3.4, None),
    (INF, 6.64, None),  # 17: stop
    (-18.579, 3.55, (1.48749, 70.2)),
    (-15.481, 1.6, (1.84666, 23.8)),
    (-42.869, 0.2, None),  # 20
    (103.587, 8.2, (1.618, 63.4)),
    (-28.2, 0.2, None),
    (-116.641, 6.0, (1.851, 40.4)),
    (-33.79, 38.48, None),
]


def value(x):
    return float(np.ravel(x)[0])


def build():
    lens = Optic("US7944625B2/example-3")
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
