"""US6128140A/embodiment-4: zoom lens, 14 elements, 45.02 mm, f/4.5. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 16
EPD = 45.02 / 4.5

ASPHERES = {  # surface: conic constant, A4, A6, A8
    6: (-1.0, 1.909e-05, -4.356e-08, 1e-10),
    25: (-1.0, -4.099e-05, -5.54e-08, -3.626e-10),
}

ROWS = [  # radius, thickness, (index, Abbe number)
    (445.92, 1.8, (1.84666, 23.8)),  # 1
    (81.224, 5.75, (1.7725, 49.6)),
    (-2385.674, 0.1, None),
    (47.974, 4.73, (1.7725, 49.6)),
    (128.252, 12.2, None),  # 5
    (159.75, 0.3, (1.5263, 51.1)),
    (102, 1.3, (1.83481, 42.7)),
    (14.372, 5.73, None),
    (-40.949, 4.85, (1.51742, 52.4)),
    (-16.57, 1.2, (1.83481, 42.7)),  # 10
    (-234, 0.11, None),
    (52.969, 4.23, (1.84666, 23.8)),
    (-26.25, 0.23, None),
    (-23.44, 1.2, (1.804, 46.6)),
    (-354.6, 6.58, None),  # 15
    (INF, 1.2, None),  # 16: stop
    (37.78, 4.52, (1.618, 63.4)),
    (-46.694, 0.1, None),
    (21.73, 4.4, (1.48749, 70.2)),
    (600, 2.5, None),  # 20
    (-38.754, 1.2, (1.84666, 23.8)),
    (90.467, 4.02, None),
    (42.227, 5.0, (1.60311, 60.7)),
    (-24.14, 0.1, None),
    (-376.147, 2.0, (1.75041, 45.4)),  # 25
    (35, 55.08, None),
]


def value(x):
    return float(np.ravel(x)[0])


def build():
    lens = Optic("US6128140A/embodiment-4")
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
