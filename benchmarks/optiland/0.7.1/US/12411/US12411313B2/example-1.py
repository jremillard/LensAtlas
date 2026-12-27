"""US12411313B2/example-1: wide-angle lens, 16 elements, 14.13 mm, f/1.44. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 13
EPD = 14.13 / 1.44

ROWS = [  # radius, thickness, (index, Abbe number)
    (110.324, 2.3, (1.51633, 64.06)),  # 1
    (19.6086, 9.7718, None),
    (78.2363, 0.9, (1.497, 81.61)),
    (30.4787, 5.7432, None),
    (-24.3076, 0.97, (1.437, 95.1)),  # 5
    (-121.0569, 3.7771, (1.88577, 24.97)),
    (-30.9381, 0.9307, None),
    (-21.3149, 0.89, (1.77418, 26.29)),
    (41.5751, 3.0241, (1.90607, 36.36)),
    (-61.7315, 0.1001, None),  # 10
    (114.3593, 1.693, (1.80139, 45.45)),
    (-120.7226, 3.0002, None),
    (INF, 9.5958, None),  # 13: stop
    (-52.6177, 0.97, (1.48, 58.75)),
    (22.8841, 5.7784, (1.64143, 59.43)),  # 15
    (-55.7073, 2.5002, None),
    (21.4838, 8.2399, (1.497, 81.61)),
    (-24.2389, 1.0, (1.99466, 27.56)),
    (-46.2314, 0.1, None),
    (69.6969, 3.0676, (1.95906, 17.47)),  # 20
    (-90.6891, 1.213, None),
    (44.3633, 4.8123, (1.497, 81.61)),
    (-30.1157, 0.9, (1.94822, 17.59)),
    (58.5883, 1.3637, None),
    (-223.4266, 1.32, (1.80999, 37.8)),  # 25
    (371.8882, 3.6004, None),
    (98.2396, 1.4768, (1.5093, 64.64)),
    (191.0178, 8.0, None),
    (INF, 2.85, (1.5168, 64.2)),
    (INF, 1.0894, None),  # 30
]

ASPHERES = {  # surface: K, A3, A4, ... A20
    1: (0.0, -9.3580727e-20, 2.4644288e-04, -4.2896868e-05, 1.9419119e-06, 4.628407e-07, -5.7365327e-08, -1.6970471e-09, 5.2509028e-10, -6.2943868e-12, -2.4518209e-12, 8.2361473e-14, 5.9561303e-15, -3.1232249e-16, -5.9400178e-18, 5.3844089e-19, -1.7541027e-21, -3.5819714e-22, 5.5269274e-24),
    2: (0.0, -8.7960764e-20, 2.1034955e-04, -1.6543994e-05, -5.2191515e-06, 1.0207354e-06, 5.9697925e-08, -2.2315116e-08, -1.1440197e-10, 2.6124921e-10, -4.5183564e-12, -1.7907238e-12, 5.2067492e-14, 7.1968692e-15, -2.5892172e-16, -1.5720654e-17, 6.333926e-19, 1.4415208e-20, -6.2209491e-22),
    11: (0.0, -7.4340609e-20, -6.3895696e-06, 9.9426856e-06, -5.0623177e-06, 8.0838774e-07, 1.135524e-07, -5.0180657e-08, 1.5074879e-09, 1.1347076e-09, -9.567674e-11, -1.2970512e-11, 1.5957472e-12, 7.5953943e-14, -1.2905113e-14, -1.906132e-16, 5.1407504e-17, 6.9997911e-20, -7.935436e-20),
    12: (0.0, 2.3414365e-20, 2.3320111e-05, -3.5875488e-06, -1.0251498e-06, 6.9728409e-07, -8.5963084e-08, -1.6043027e-08, 4.1312098e-09, 4.0627255e-11, -7.3087922e-11, 3.0912018e-12, 6.1360503e-13, -4.5671712e-14, -2.1835535e-15, 2.5588892e-16, 2.7172112e-19, -5.174721e-19, 1.127989e-20),
    25: (0.0, -3.2526065e-20, 9.6539794e-05, -3.6755863e-05, 7.0181254e-06, 1.1209771e-06, -5.0120508e-07, -5.1433655e-09, 1.4664941e-08, -5.7842884e-10, -2.3294559e-10, 1.6331751e-11, 1.9858634e-12, -1.9693441e-13, -7.2828931e-15, 1.1539062e-15, -4.475317e-18, -2.684363e-18, 7.4930186e-20),
    26: (0.0, -1.0426587e-18, 1.5520898e-04, -8.4406292e-06, -7.2216443e-06, 3.4973213e-06, -1.9120695e-07, -1.5503487e-07, 2.1984672e-08, 2.7354069e-09, -6.6513588e-10, -8.5325841e-12, 9.3994458e-12, -3.6133308e-13, -5.9956448e-14, 4.7238637e-15, 8.2754811e-17, -1.7850595e-17, 4.7811742e-19),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US12411313B2/example-1")
lens.surfaces.add(index=0, thickness=INF)
for i, (radius, thickness, glass) in enumerate(ROWS, start=1):
    extra = {}
    if i in ASPHERES:
        conic, *terms = ASPHERES[i]
        extra = {
            "surface_type": "odd_asphere",
            "conic": conic,
            "coefficients": [0.0, 0.0, *terms],  # starts with r^1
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
# From surface 28, the last one with power, with the plates as thickness / index.
out["bf"] = paraxial_focus(lens) + (
    sum(t / (glass[0] if glass else 1) for _, t, glass in ROWS[27:-1])
)
print(json.dumps(out))
