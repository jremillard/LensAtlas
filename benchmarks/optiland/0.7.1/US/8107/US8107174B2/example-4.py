"""US8107174B2/example-4: camera lens, 7 elements, 24.401 mm, f/3.62. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 9
EPD = 24.401 / 3.62

ASPHERES = {  # surface: conic constant, A4, A6, A8, A10, A12
    4: (-0.1911, -3.2349e-05, 7.0644e-08, -1.2501e-07, 3.4516e-09, -6.0254e-11),
}

ROWS = [  # radius, thickness, (index, Abbe number)
    (16.0478, 1.0, (1.755, 52.29)),  # 1
    (7.9274, 3.0, None),
    (10.0991, 1.0, (1.58913, 61.18)),
    (6.8029, 4.0, None),
    (32.0272, 3.0, (1.71736, 29.52)),  # 5
    (-43.9577, 1.0, None),
    (32.6637, 5.0, (1.48749, 70.45)),
    (-11.6735, 0.5, None),
    (INF, 1.5, None),  # 9: stop
    (-17.5914, 1.5, (1.90366, 31.27)),  # 10
    (26.5782, 1.0, None),
    (-56.3638, 2.5, (1.59319, 67.87)),
    (-12.4855, 0.1, None),
    (-31.8451, 2.0, (1.603, 65.47)),
    (-14.5224, 37.978, None),  # 15
]


def value(x):
    return float(np.ravel(x)[0])


def build():
    lens = Optic("US8107174B2/example-4")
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
