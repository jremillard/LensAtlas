"""US9304297B2/example-2: miniature camera lens, 6 elements, 2.9 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 3
EPD = 2.9 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius, thickness, (index, Abbe number)
    (-2.51081, 0.433, (1.527, 64.1)),  # 1
    (-3.47675, 0.0, None),
    (INF, 0.07, None),  # 3: stop
    (2.62653, 1.012, (1.5325, 56.1)),
    (-0.9559, 0.07, None),  # 5
    (-1.34751, 0.3, (1.63351, 23.63)),
    (-8.24678, 0.661, None),
    (-0.75542, 0.5, (1.521, 45.1)),
    (-0.9116, 0.081, None),
    (3.15731, 0.679, (1.528, 63.1)),  # 10
    (-5.61402, 0.07, None),
    (5.73908, 0.34, (1.528, 50.5)),
    (1.36932, 0.4, None),
    (INF, 0.145, (1.51633, 64.14)),
    (INF, 0.469, None),  # 15
]

ASPHERES = {  # surface: K, A3, A4, ... A10
    1: (-0.58887618, 4.7014913e-03, 4.3153179e-04, -2.6328977e-03, -4.7669441e-03, -5.4473718e-03, 2.297889e-03, 2.8579548e-02, -9.2603722e-03),
    2: (-1.70001476, 3.7626887e-04, 3.4221039e-04, 4.4219566e-05, -1.8256246e-02, -9.5689235e-02, 2.7002979e-02, 2.4619793e-01, -2.1947013e-02),
    4: (-24.1994, -1.4494915e-02, 2.6204798e-01, -5.116247e-01, 4.3331547e-01, -1.2312068e-01, -4.6802979e-01, 6.4402813e-01, -3.2072404e-01),
    5: (-0.36469101, 2.1764267e-01, -3.1970085e-02, 1.2367784e-01, -2.2800906e-01, -1.0588412e-01, 5.3823807e-02, -1.1641464e-01, 2.746589e-01),
    6: (-4.3671476, 2.2253422e-01, -2.1650125e-01, 8.662661e-02, -3.2519174e-01, -1.4362916e-01, 2.5858401e-01, -2.56882e-02, 1.1043061e-01),
    7: (-7.1063757, 4.3804073e-02, -8.1409019e-02, 4.3057062e-01, -9.947995e-01, 8.6636354e-01, -2.4464583e-01, -2.6425944e-02, 5.6158128e-03),
    8: (-1.10437635, -2.7054525e-01, 1.14287e+00, -3.1255569e+00, 5.0971374e+00, -4.2058112e+00, 1.2419905e+00, 4.5806551e-01, -2.8852478e-01),
    9: (-1.11684864, -2.2239094e-01, 7.8610644e-01, -1.7732885e+00, 1.9865227e+00, -9.7869299e-01, -6.9958089e-02, 2.702228e-01, -6.3518107e-02),
    10: (-1.15600874, -2.5056398e-02, -4.4211782e-02, -7.1740627e-03, -7.4459186e-04, 5.845719e-04, 5.3270697e-04, 2.5352447e-05, -7.8948458e-04),
    11: (-0.31629997, -4.559694e-02, 2.9973211e-02, -2.387518e-03, -2.2854919e-03, -1.023201e-03, -3.6556607e-04, 2.4483047e-05, 2.2364641e-04),
    12: (-6.3965188, 8.6178343e-02, -5.3602529e-01, 4.7530748e-01, -1.3906127e-01, -4.0965396e-02, 4.2408864e-02, -1.1329835e-02, 1.0244273e-03),
    13: (-8.05167, 1.0927723e-01, -2.3684926e-01, 1.1897528e-01, 2.9845832e-02, -6.0299162e-02, 2.7536067e-02, -5.6116826e-03, 4.2955214e-04),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US9304297B2/example-2")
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
# From surface 13, the last one with power, with the plates as thickness / index.
out["bf"] = paraxial_focus(lens) + (
    sum(t / (glass[0] if glass else 1) for _, t, glass in ROWS[12:-1])
)
print(json.dumps(out))
