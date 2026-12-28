"""US8014080B1/embodiment-1: miniature camera lens, 4 elements, 4.54 mm, f/2.07. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 3
EPD = 4.54 / 2.07

ASPHERES = {  # surface: conic constant, A4, A6, A8, A10, A12
    1: (-5.01259, -0.0475726, 0.00604726, -0.00310597, 0.000110855, 0.0),
    2: (-1.41213, -0.0792436, 0.00962429, -0.00948463, 0.00117155, 0.0),
    4: (-5.93643, -0.0332669, -0.0217666, 0.0039361, -0.00952133, 0.0),
    5: (-0.075377, -0.0167292, -0.00213748, -0.00207349, 0.0, 0.0),
    6: (-1.94431, 0.01565, 0.00940933, 0.00273102, -0.00130245, 0.00012189),
    7: (-0.675445, 0.0827291, 0.00648221, -0.00155081, 0.000258073, 0.0),
    8: (-6.25837, -0.00353666, 2.85482e-05, 5.24336e-05, -1.22582e-05, 0.0),
    9: (-6.15613, -0.0134584, 0.00231506, -0.000222626, 4.54896e-06, 0.0),
}

ROWS = [  # radius, thickness, (index, Abbe number)
    (3.2871, 0.309, (1.632, 23.4)),  # 1
    (2.2894, 0.182, None),
    (INF, 0.151, None),  # 3: stop
    (4.1908, 1.42, (1.544, 55.9)),
    (-2.26608, 1.202, None),  # 5
    (-0.68837, 0.557, (1.632, 23.4)),
    (-1.32175, 0.087, None),
    (1.6639, 1.299, (1.544, 55.9)),
    (3.8645, 0.5, None),
    (INF, 0.3, (1.517, 64.2)),  # 10
    (INF, 0.3, None),
    (INF, 0.4, (1.517, 64.2)),
    (INF, 0.786, None),
]


def value(x):
    return float(np.ravel(x)[0])


def build():
    lens = Optic("US8014080B1/embodiment-1")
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
