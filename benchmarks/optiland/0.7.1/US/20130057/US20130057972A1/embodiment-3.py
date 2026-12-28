"""US20130057972A1/embodiment-3: camera lens, 7 elements, 16.12 mm, f/2.47. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 8
EPD = 16.12 / 2.47

ASPHERES = {  # surface: conic constant, A4, A6, A8
    4: (-1.0, 0.000173, 1.35e-06, -9.33e-09),
    14: (-1.0, 4.47e-05, 1.57e-07, 5.89e-09),
}

ROWS = [  # radius, thickness, (index, Abbe number)
    (19.94, 1.3, (1.48749, 70.4)),  # 1
    (8.384, 2.63, None),
    (15.254, 1.2, (1.58313, 59)),
    (8.078, 2.14, None),
    (30.486, 1.2, (1.64769, 33.8)),  # 5
    (11.391, 2.75, (1.834, 37.3)),
    (82.868, 3.62, None),
    (INF, 3.76, None),  # 8: stop
    (27.329, 3.1, (1.755, 52.3)),
    (-18.109, 2.34, None),  # 10
    (-29.051, 0.9, (1.84666, 23.8)),
    (29.051, 0.67, None),
    (102.394, 2.84, (1.75501, 51.2)),
    (-16.783, 19.12, None),
    (INF, 2.92, (1.5168, 64.2)),  # 15
    (INF, 0.52, None),
]


def value(x):
    return float(np.ravel(x)[0])


def build():
    lens = Optic("US20130057972A1/embodiment-3")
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
