"""US5233474A/example-1: camera lens, 5 elements, 100 mm, f/2.8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 7
EPD = 100 / 2.8

ASPHERES = {  # surface: conic constant, A4
    8: (0.0, -7.926e-07),
}

ROWS = [  # radius, thickness, (index, Abbe number)
    (1351, 10.43, (1.58913, 61.2)),  # 1
    (-1509.94, 0.35, None),
    (225.4, 8.34, (1.62041, 60.3)),
    (49.74, 69.55, None),
    (84.27, 38.23, (1.7725, 49.6)),  # 5
    (-169.98, 3.571, None),
    (INF, 14.509, None),  # 7: stop
    (-84.6, 6.95, (1.7847, 26.2)),
    (124.89, 2.29, None),
    (686.55, 11.14, (1.7725, 49.6)),  # 10
    (-64.47, 127.2, None),
]


def value(x):
    return float(np.ravel(x)[0])


def build():
    lens = Optic("US5233474A/example-1")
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
