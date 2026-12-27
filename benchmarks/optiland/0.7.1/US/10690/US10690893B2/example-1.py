"""US10690893B2/example-1: camera lens, 10 elements, 12.309 mm, f/2.81. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 9
EPD = 12.309 / 2.81

ROWS = [  # radius, thickness, (index, Abbe number)
    (15.4932, 2.0, (1.85, 22.73)),  # 1
    (9.63677, 3.714, None),
    (34.50672, 2.0, (1.56867, 58.27)),
    (9.19393, 6.907, None),
    (-13.79885, 2.318, (1.59522, 67.73)),  # 5
    (-22.95501, 0.825, None),
    (40.04317, 3.774, (1.85001, 33.64)),
    (-30.43609, 9.306, None),
    (INF, 2.463, None),  # 9: stop
    (94.57214, 2.652, (1.81626, 46.37)),  # 10
    (-32.98245, 0.2, None),
    (36.63451, 0.9, (1.62851, 53.9)),
    (16.17848, 0.443, None),
    (23.34929, 5.964, (1.497, 81.54)),
    (-10.04173, 1.0, (1.85001, 22.5)),  # 15
    (-16.17434, 3.196, None),
    (-16.74115, 1.0, (1.81158, 24.42)),
    (209.7208, 7.362, None),
    (34.58466, 6.5, (1.69098, 52.95)),
    (-19.76736, 5.0, None),  # 20
    (INF, 1.0, (1.51633, 64.14)),
    (INF, 6.883, None),
]

ASPHERES = {  # surface: K, A3, A4, ... A20
    3: (0.0, -1.3552527e-18, 3.9355827e-04, 6.9337766e-05, -2.8850279e-05, 1.2611101e-06, 4.9225199e-07, -4.5212614e-08, -4.6895954e-09, 5.7076506e-10, 3.0053952e-11, -3.8999669e-12, -1.572729e-13, 1.5296232e-14, 6.7172302e-16, -3.2320973e-17, -1.7901424e-18, 2.8482993e-20, 2.0045261e-21),
    4: (0.0, 0.0, 2.9542696e-04, 1.6913579e-04, -4.7448467e-05, -3.3372287e-06, 2.186422e-06, -5.2763019e-08, -5.1942602e-08, 3.3892228e-09, 6.6701277e-10, -5.8100836e-11, -4.9719701e-12, 4.725281e-13, 2.0550507e-14, -1.8903793e-15, -3.8925702e-17, 2.9978334e-18, 1.5183364e-20),
    19: (0.0, -6.2743181e-20, -1.2322284e-05, -7.0252476e-06, -2.4685147e-07, 3.9212906e-07, -1.7491411e-08, -1.2389531e-08, 1.1712211e-09, 2.1626782e-10, -2.758093e-11, -2.2517787e-12, 3.5040235e-13, 1.3943471e-14, -2.5542034e-15, -4.7363586e-17, 1.0070367e-17, 6.7898086e-20, -1.6659363e-20),
    20: (0.0, -2.5097273e-20, 6.640784e-05, -1.4190657e-05, -1.5315236e-06, 1.0545097e-06, -3.2226118e-08, -3.384919e-08, 2.673406e-09, 6.0024405e-10, -6.3465563e-11, -6.3186032e-12, 7.8747359e-13, 3.9336972e-14, -5.5122528e-15, -1.3393439e-16, 2.0642013e-17, 1.9240071e-19, -3.2212415e-20),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US10690893B2/example-1")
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
# From surface 20, the last one with power, with the plates as thickness / index.
out["bf"] = paraxial_focus(lens) + (
    sum(t / (glass[0] if glass else 1) for _, t, glass in ROWS[19:-1])
)
print(json.dumps(out))
