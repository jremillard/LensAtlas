"""US12817152B2/example-1: camera lens, 8 elements, 39.17 mm, f/3.6. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 4
EPD = 39.17 / 3.6

ROWS = [  # radius, thickness, (index, Abbe number)
    (17.19846, 0.92, (1.62004, 36.26)),  # 1
    (10.12038, 3.769, (1.64, 60.2)),
    (42.34013, 4.981, None),
    (INF, 3.95, None),  # 4: stop
    (-31.63718, 1.27, (1.60342, 38.03)),  # 5
    (16.54695, 5.0, (1.83481, 42.72)),
    (-29.6529, 2.25, None),
    (-7.69859, 2.0, (1.68948, 31.02)),
    (-10.97381, 2.685, None),
    (141.15091, 4.378, (1.85108, 40.12)),  # 10
    (-380.08659, 5.823, None),
    (-17.99242, 1.0, (1.58144, 40.75)),
    (-36.33207, 0.5, None),
    (223.54762, 3.066, (1.8919, 37.13)),
    (-511.14616, 6.596, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    8: (-1.0, 2.9084412e-04, -1.4614908e-07, -1.1609589e-08, 1.5647083e-10, 3.8152823e-13, -3.0142992e-14, 4.2796907e-17, 2.1723092e-18, -1.0625629e-20),
    9: (-1.0, 2.1122555e-04, 8.6631017e-08, 5.3668048e-09, -4.4995346e-12, -4.2413584e-13, -5.8661475e-17, -2.8767272e-18, 2.0876373e-19, -8.7754928e-22),
    10: (-1.0, -1.3745177e-04, 3.0220088e-07, 1.2384234e-10, 8.9845524e-13, -8.4865883e-16, -4.6373786e-19, -1.5360996e-20, -4.0024922e-22, 1.1583699e-24),
    11: (-1.0, -9.4935854e-05, 5.1361077e-08, 3.4477643e-10, -3.1737706e-12, 4.0817434e-15, 1.5864915e-17, -1.5143324e-20, -4.6354302e-22, 1.2491368e-24),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US12817152B2/example-1")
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
