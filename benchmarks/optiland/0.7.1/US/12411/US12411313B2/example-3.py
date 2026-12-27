"""US12411313B2/example-3: wide-angle lens, 15 elements, 14.23 mm, f/1.44. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 13
EPD = 14.23 / 1.44

ROWS = [  # radius, thickness, (index, Abbe number)
    (101.5471, 2.3, (1.51633, 64.06)),  # 1
    (19.7756, 9.8689, None),
    (77.0426, 0.9, (1.497, 81.61)),
    (30.174, 5.8505, None),
    (-23.8497, 0.97, (1.437, 95.1)),  # 5
    (-126.0926, 3.9309, (1.89797, 26.88)),
    (-30.9336, 0.9351, None),
    (-21.2793, 0.89, (1.77144, 26.43)),
    (40.6907, 3.0872, (1.90752, 35.48)),
    (-61.8451, 0.1, None),  # 10
    (115.7038, 1.6994, (1.80139, 45.45)),
    (-120.2774, 3.0001, None),
    (INF, 9.3175, None),  # 13: stop
    (-49.405, 0.97, (1.48242, 58.3)),
    (23.0684, 5.7419, (1.64044, 59.48)),  # 15
    (-56.1614, 2.5002, None),
    (21.496, 8.2431, (1.497, 81.61)),
    (-24.2022, 1.0, (1.99622, 27.66)),
    (-46.3271, 0.1356, None),
    (68.7342, 3.0955, (1.95906, 17.47)),  # 20
    (-89.4841, 1.2081, None),
    (44.4443, 4.7759, (1.497, 81.61)),
    (-30.554, 0.9, (1.95206, 17.4)),
    (60.0638, 1.4458, None),
    (-293.4691, 1.32, (1.80999, 37.45)),  # 25
    (1481.1022, 11.076, None),
    (INF, 2.85, (1.5168, 64.2)),
    (INF, 2.5268, None),
]

ASPHERES = {  # surface: K, A3, A4, ... A20
    1: (0.0, 3.7432291e-19, 2.556363e-04, -4.3418651e-05, 1.8299916e-06, 4.7642312e-07, -5.6600199e-08, -1.8633641e-09, 5.2331249e-10, -5.1308968e-12, -2.4643257e-12, 7.7492788e-14, 6.0687926e-15, -3.0031131e-16, -6.3151908e-18, 5.2233016e-19, -1.1577796e-21, -3.4912875e-22, 5.150956e-24),
    2: (0.0, 0.0, 2.1573204e-04, -1.5902168e-05, -5.2713152e-06, 1.0094197e-06, 6.0909018e-08, -2.2204206e-08, -1.3468042e-10, 2.6068308e-10, -4.3175451e-12, -1.789718e-12, 5.0910162e-14, 7.1999586e-15, -2.5516741e-16, -1.5737404e-17, 6.2705286e-19, 1.4436543e-20, -6.1774569e-22),
    11: (0.0, 1.0536464e-19, 4.89467e-06, 8.9761069e-06, -5.3597595e-06, 1.0558832e-06, 9.1370511e-08, -5.9402104e-08, 3.0180597e-09, 1.3040276e-09, -1.3488238e-10, -1.4668718e-11, 2.154615e-12, 8.4834568e-14, -1.7541353e-14, -2.093011e-16, 7.2548263e-17, 6.7970766e-20, -1.2060742e-19),
    12: (0.0, -2.8097238e-20, 3.1471638e-05, -3.4874833e-06, -1.2210254e-06, 7.9309953e-07, -8.691924e-08, -2.1049551e-08, 4.5534242e-09, 1.7670465e-10, -8.923003e-11, 9.8605943e-13, 9.1026367e-13, -2.6987126e-14, -5.1576978e-15, 1.6710822e-16, 1.591993e-17, -3.4243665e-19, -2.2636736e-20),
    25: (0.0, 2.1684043e-20, 9.2519104e-05, -3.2426176e-05, 6.4593238e-06, 9.3410386e-07, -4.6015332e-07, -1.0522416e-09, 1.3483605e-08, -6.1406687e-10, -2.149271e-10, 1.6126607e-11, 1.8406398e-12, -1.8992571e-13, -6.8322003e-15, 1.0989691e-15, -3.4095781e-18, -2.5349836e-18, 6.7179824e-20),
    26: (0.0, -1.0426587e-18, 1.5973417e-04, -7.9531157e-06, -7.314254e-06, 3.4368764e-06, -1.9091693e-07, -1.5161753e-07, 2.2064141e-08, 2.6459474e-09, -6.6757744e-10, -7.2551557e-12, 9.4356112e-12, -3.7169345e-13, -6.0274798e-14, 4.7688849e-15, 8.4364753e-17, -1.793228e-17, 4.7454974e-19),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US12411313B2/example-3")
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
# From surface 26, the last one with power, with the plates as thickness / index.
out["bf"] = paraxial_focus(lens) + (
    sum(t / (glass[0] if glass else 1) for _, t, glass in ROWS[25:-1])
)
print(json.dumps(out))
