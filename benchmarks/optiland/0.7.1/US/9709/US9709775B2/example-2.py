"""US9709775B2/example-2: miniature camera lens, 6 elements, 3.034 mm, f/2.16. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 3.034 / 2.16

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.129, None),  # 1: stop
    (1.51385, 0.489, (1.54492, 55.89)),
    (4.28784, 0.201, None),
    (3.04013, 0.263, (1.63351, 23.63)),
    (1.85241, 0.176, None),  # 5
    (7.31246, 0.401, (1.54492, 55.89)),
    (22.23331, 0.165, None),
    (-10.98351, 0.4, (1.54492, 55.89)),
    (-0.74798, 0.1, None),
    (-1.43253, 0.325, (1.63351, 23.63)),  # 10
    (-2.01251, 0.111, None),
    (6.61021, 0.275, (1.54492, 55.89)),
    (0.79041, 0.4, None),
    (INF, 0.145, (1.51633, 64.14)),
    (INF, 0.477, None),  # 15
]

ASPHERES = {  # surface: K, A3, A4, ... A10
    2: (-1.63768363, -3.6678849e-02, 3.0835437e-01, -9.4749695e-01, 1.8218543e+00, -2.174659e+00, 2.3521836e+00, -2.552374e+00, 1.2506477e+00),
    3: (-4.6515188, -3.990915e-03, -2.2288258e-01, 4.2646045e-01, -1.3480768e+00, 1.5813259e+00, -1.9517361e-01, -1.467005e+00, 9.5962275e-01),
    4: (5.9084607, 3.5653426e-02, -8.2769129e-01, 1.5121944e+00, -3.5074036e+00, 3.8863977e+00, -2.9150404e+00, 1.5821644e+00, 2.9378747e-03),
    5: (-29.897945, 2.8717163e-02, -2.9280863e-02, 1.6049743e+00, -7.2952907e+00, 1.3018856e+01, -1.2457391e+01, 6.5281496e+00, -1.4321174e+00),
    6: (-28.320533, -5.7459708e-02, 3.890441e-01, -1.8537498e+00, 3.5499103e+00, -7.1577856e-01, -5.4450841e+00, 6.3294833e+00, -2.1927643e+00),
    7: (-9.334966, -1.1289481e-01, 6.1174362e-01, -3.4422668e+00, 8.399402e+00, -1.2365894e+01, 1.1084286e+01, -5.6078553e+00, 1.2783382e+00),
    8: (26.024535, 8.6398406e-03, -1.5016525e-01, 4.3408801e-01, -4.3828327e-01, 1.6107714e-01, -6.3686023e-02, -4.1192953e-02, 3.9274039e-02),
    9: (-3.6322193, 1.3385304e-01, -3.1325016e-02, -4.5627655e-01, 1.8423968e+00, -3.0898692e+00, 2.9980463e+00, -1.5781508e+00, 3.3405388e-01),
    10: (-7.5075494, 2.7507054e-01, 9.4206971e-02, -3.8630138e-01, 3.703726e-04, 1.3897427e-01, -1.269531e-02, 1.3631137e-02, -1.5111878e-02),
    11: (-13.123974, 1.0817988e-01, -5.8975439e-02, -3.3562334e-03, 3.9388944e-02, -7.4882781e-02, 3.2943744e-02, 5.7401815e-03, -3.8255889e-03),
    12: (-14.379446, -2.1874127e-01, -2.4604774e-01, 3.8676516e-01, -8.3764369e-02, -6.59291e-02, 3.7459973e-02, -5.7677694e-03, 2.2141173e-05),
    13: (-5.2720944, -1.7967109e-01, -1.9410309e-02, 1.6597318e-01, -1.3679023e-01, 3.1227258e-02, 1.5417515e-02, -1.0178048e-02, 1.6498232e-03),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US9709775B2/example-2")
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
