"""US12366726B2/example-3: camera lens, 16 elements, 24.48 mm, f/1.44. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 16
EPD = 24.48 / 1.44

ROWS = [  # radius, thickness, (index, Abbe number)
    (110.478, 1.2, (1.48749, 70.2)),  # 1
    (21.266, 11.48, None),
    (-29.64, 1.0, (1.497, 81.5)),
    (49.198, 3.48, None),
    (94.394, 10.37, (1.91082, 35.3)),  # 5
    (-22.678, 1.2, (1.85478, 24.8)),
    (-65.536, 1.0, None),
    (-3505.263, 2.73, (1.59282, 68.6)),
    (-110.997, 4.9, None),
    (41.287, 4.41, (1.59282, 68.6)),  # 10
    (3116.861, 1.29, None),
    (140.24, 6.13, (1.804, 46.6)),
    (-34.574, 1.0, (1.5666, 19.1)),
    (-27.319, 0.99, (1.59551, 39.2)),
    (61.895, 3.3, None),  # 15
    (INF, 6.65, None),  # 16: stop
    (-33.899, 5.61, (1.59522, 67.7)),
    (-15.08, 0.9, (1.68893, 31.1)),
    (-1688.609, 0.15, None),
    (35.766, 9.47, (1.59282, 68.6)),  # 20
    (-33.311, 0.15, None),
    (140.088, 3.9, (1.854, 40.4)),
    (-70.411, 1.0, None),
    (87.268, 1.0, (1.6134, 44.3)),
    (26.907, 6.4, None),  # 25
    (-64.818, 1.0, (1.85478, 24.8)),
    (746.64, 0.22, None),
    (61.048, 4.14, (1.92286, 20.9)),
    (-4739.779, 13.46, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10
    22: (0.0, -2.75324e-05, -4.86143e-08, -1.73828e-10, 9.21692e-13),
    23: (0.0, -1.02537e-05, -4.09503e-08, -3.61973e-11, 5.72179e-13),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US12366726B2/example-3")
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
