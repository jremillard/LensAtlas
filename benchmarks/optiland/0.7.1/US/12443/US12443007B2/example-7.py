"""US12443007B2/example-7: wide-angle lens, 12 elements, 8.211 mm, f/3.6. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 14
EPD = 8.211 / 3.6

ROWS = [  # radius, thickness, (index, Abbe number)
    (45.15513, 1.0, (1.72916, 54.68)),  # 1
    (13.20789, 2.4, None),
    (174.41661, 1.35, (1.58313, 59.46)),
    (12.0862, 5.68, None),
    (INF, 0.8, (1.603, 65.44)),  # 5
    (11.21958, 2.22, None),
    (26.59657, 3.29, (1.61266, 44.46)),
    (-108.86637, 3.128, None),
    (36.76899, 2.45, (1.58313, 59.46)),
    (-188.30998, 3.801, None),  # 10
    (17.18628, 1.52, (1.91082, 35.25)),
    (9.0837, 3.8, (1.6541, 39.54)),
    (-23.29081, 1.7, None),
    (INF, 2.58, None),  # 14: stop
    (16.09332, 0.96, (1.95375, 32.33)),  # 15
    (6.7827, 2.98, (1.4565, 90.27)),
    (38.40003, 2.87, None),
    (137.0576, 3.97, (1.58313, 59.46)),
    (-11.91332, 0.2, None),
    (INF, 0.9, (1.91082, 35.25)),  # 20
    (14.0436, 8.63, (1.497, 81.54)),
    (-23.92085, 8.622, None),
    (INF, 2.85, (1.5168, 64.2)),
    (INF, 1.104, None),
]

ASPHERES = {  # surface: K, A4, A5, ... A16
    3: (-4.0000004, 4.9487091e-04, 4.9741863e-04, -1.654081e-04, 1.751983e-05, -4.0747508e-07, -1.4731992e-08, -4.4813603e-09, 0.0, -2.4901866e-11, 9.5563701e-12, -1.3239953e-12, 7.2564061e-14, -1.4450456e-15),
    4: (0.3330054, 1.1246059e-03, -4.691084e-04, 3.9012925e-04, -1.4261742e-04, 2.3303155e-05, -1.5623393e-06, -2.5013434e-08, 0.0, -2.3194237e-09, 3.4506102e-10, -3.0305885e-11, 1.2811186e-12, -1.9371825e-14),
    9: (-1.87313612, -1.0196629e-06, -9.3998369e-05, 2.9084823e-05, -1.5051023e-06, -7.6112222e-07, 2.9450842e-08, 2.3172404e-08, 0.0, 2.3383099e-09, -8.5382189e-10, 1.3237416e-10, -9.452883e-12, 2.6075998e-13),
    10: (-4.0, 2.2546535e-04, -3.61923e-04, 1.6675347e-04, -2.7532931e-05, -3.2221691e-06, 1.5778332e-06, -5.6592891e-08, -3.7290165e-08, 4.8360862e-09, -4.6760331e-11, -1.0578917e-11, -1.3117822e-12, 1.2124261e-13),
    18: (3.9989554, 2.6245673e-04, -2.745841e-04, 1.0938223e-04, -1.8437536e-05, -1.0204552e-06, 6.2231054e-07, 1.1160608e-08, -6.742695e-09, -5.3228796e-09, 1.5553671e-09, -1.6347919e-10, 7.2844763e-12, -1.0256516e-13),
    19: (0.1376218, 4.6484978e-05, 1.4308724e-04, -1.1163781e-04, 3.8111592e-05, -5.8248842e-06, -1.8944463e-08, 9.8547972e-08, -8.8876089e-10, -1.2437786e-09, -2.3619694e-10, 8.3049095e-11, -7.8530735e-12, 2.6121335e-13),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US12443007B2/example-7")
lens.surfaces.add(index=0, thickness=INF)
for i, (radius, thickness, glass) in enumerate(ROWS, start=1):
    extra = {}
    if i in ASPHERES:
        conic, *terms = ASPHERES[i]
        extra = {
            "surface_type": "odd_asphere",
            "conic": conic,
            "coefficients": [0.0, 0.0, 0.0, *terms],  # starts with r^1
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
# From surface 22, the last one with power, with the plates as thickness / index.
out["bf"] = paraxial_focus(lens) + (
    sum(t / (glass[0] if glass else 1) for _, t, glass in ROWS[21:-1])
)
print(json.dumps(out))
