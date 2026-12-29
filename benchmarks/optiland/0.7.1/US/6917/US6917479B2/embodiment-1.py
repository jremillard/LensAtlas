"""US6917479B2/embodiment-1: camera lens, 4 elements, 4.5 mm, f/2.82. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1  # the stop is 0.15 in front of it, no result depends on that
EPD = 4.5 / 2.82

ASPHERES = {  # surface: conic constant, A4, A6, A8, A10
    5: (0.0, 0.0160073, -0.00822184, 0.00125395, 0.0),
    6: (-5.182678, -0.0551418, 0.0150488, -0.00328615, 0.000255345),
    7: (0.0, -0.0491192, -0.0075578, 0.00238448, -0.000305757),
    8: (-1.85383, -0.0578054, 0.00250117, 0.000520886, -7.42182e-05),
}

ROWS = [  # radius, thickness, (index, Abbe number)
    (4.504, 1.26, (1.806, 46.5)),  # 1: stop
    (-8.721, 0.47, None),
    (-2.5, 0.5, (1.847, 23.8)),
    (16.542, 0.17, None),
    (-13.967, 1.69, (1.743, 49.3)),  # 5
    (-2.093, 0.1, None),
    (2.572, 0.8, (1.525, 56.4)),
    (1.947, 1.39, None),
    (INF, 0.5, (1.517, 64.2)),
    (INF, 1.0, None),  # 10
]


def value(x):
    return float(np.ravel(x)[0])


def build():
    lens = Optic("US6917479B2/embodiment-1")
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
