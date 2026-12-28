"""US20100149663A1/embodiment-1: camera lens, 5 elements, 30.76 mm, f/2.07. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 5
EPD = 30.76 / 2.07

ASPHERES = {  # surface: conic constant, A4, A6
    4: (0.02, 1.10721e-05, 1.837e-07),
}

ROWS = [  # radius, thickness, (index, Abbe number)
    (12.875, 3.34, (1.6968, 55.5)),  # 1
    (35.4, 0.29, None),
    (13.83, 1.85, (1.68384, 31.6)),
    (8.946, 4.25, None),
    (INF, 5.4, None),  # 5: stop
    (-8.3, 0.65, (1.78472, 25.7)),
    (-53.59, 0.22, None),
    (-37.47, 3.62, (1.8042, 46.5)),
    (-11.763, 0.12, None),
    (206.3, 3.5, (1.883, 40.8)),  # 10
    (-26.52, 21.35, None),
]


def value(x):
    return float(np.ravel(x)[0])


def build():
    lens = Optic("US20100149663A1/embodiment-1")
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
