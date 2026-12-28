"""US7855840B2/table-1: projection lens, 10 elements, 16.9 mm, f/1.49. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
OBJECT_DISTANCE = 1800
STOP = 10
EPD = 16.9 / 1.49

ASPHERES = {  # surface: conic constant, A4, A6, A8, A10
    3: (0.0, 2.06533e-06, -4.51412e-08, 0.0, 0.0),
    4: (-0.51432, -1.10028e-05, -8.14152e-08, -1.18979e-12, -7.39028e-15),
    11: (0.724569, -3.98807e-05, -9.86541e-08, 2.34401e-10, 0.0),
}

ROWS = [  # radius, thickness, (index, Abbe number)
    (125.905, 1.8, (1.6968, 55.46)),  # 1
    (20.354, 2.8, None),
    (21.5, 2.2, (1.53116, 56.05)),
    (15.924, 19.453, None),
    (48.698, 2.4, (1.80518, 25.46)),  # 5
    (99.185, 10.479, None),
    (29.785, 9.5, (1.744, 44.9)),
    (-28.405, 1.3, (1.8061, 33.27)),
    (-160.096, 13.425, None),
    (INF, 2.0, None),  # 10: stop
    (-41.932, 1.4, (1.834, 37.34)),
    (279.293, 2.471, None),
    (-18.688, 1.3, (1.80518, 25.46)),
    (62.475, 6.3, (1.48749, 70.44)),
    (-21.319, 0.2, None),  # 15
    (-491.272, 6.876, (1.6968, 55.46)),
    (-23.102, 1.0, None),
    (37.982, 5.4, (1.58913, 61.25)),
    (-153.553, 6.0, None),
    (INF, 25.75, (1.5168, 64.2)),  # 20
    (INF, 3.35, None),
]


def value(x):
    return float(np.ravel(x)[0])


def build():
    lens = Optic("US7855840B2/table-1")
    lens.surfaces.add(index=0, thickness=OBJECT_DISTANCE)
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
    """Distance from the last surface of the table, for light from the object point on the axis."""
    y, u = lens.paraxial.marginal_ray()
    return -value(y[-2]) / value(u[-2])


lens = build()
out = {"f": value(lens.paraxial.f2())}
out["bf"] = paraxial_focus(lens)
print(json.dumps(out))
