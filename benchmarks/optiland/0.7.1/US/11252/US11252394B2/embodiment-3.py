"""US11252394B2/embodiment-3: wide-angle lens, 9 elements, 4.4 mm, f/4. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 11
EPD = 4.4 / 4

ROWS = [  # radius, thickness, (index, Abbe number)
    (29.003, 1.75, (2.001, 29.1)),  # 1
    (10.353, 9.81, None),
    (27.827, 0.95, (2.001, 29.1)),
    (10.911, 5.58, None),
    (-14.687, 1.0, (1.9225, 36)),  # 5
    (20.939, 0.65, None),
    (29.084, 2.26, (1.89286, 20.4)),
    (-16.39, 3.71, None),
    (INF, 8.5, (1.883, 40.8)),
    (INF, 2.21, None),  # 10
    (INF, 0.6, None),  # 11: stop
    (571.71, 1.69, (1.5231, 50.8)),
    (-20.256, 2.0, None),
    (INF, 8.5, (1.883, 40.8)),
    (INF, 1.42, None),  # 15
    (-56.169, 1.71, (1.43875, 94.7)),
    (-12.502, 0.98, None),
    (-176.273, 2.63, (1.43875, 94.9)),
    (-13.451, 0.5, None),
    (-31.094, 1.2, (2.0054, 27.7)),  # 20
    (26.939, 0.5, None),
    (25.291, 4.73, (1.43875, 94.9)),
    (-9.963, 20.0, None),
]

ASPHERES = {  # surface: K, A4, A6, A8
    16: (0.0, -3.70913e-04, -1.4562e-08, -7.58114e-08),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US11252394B2/embodiment-3")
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


def paraxial_focus(lens):
    """Distance from the last surface of the table, for light parallel to the axis."""
    y, u = lens.paraxial.marginal_ray()
    return -value(y[-2]) / value(u[-2])


out = {"f": value(lens.paraxial.f2())}
out["bf"] = paraxial_focus(lens)
print(json.dumps(out))
