"""US12320959B2/example-9: five-element f/1.38 miniature camera lens. Optiland 0.7.1."""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
D = 0.5875618
EPD = 2.72 / 1.38

L1 = L4 = L5 = (1.62, 23.5)
L2 = L3 = (1.63, 20.4)

ROWS = [  # radius, thickness, glass, K, A4 to A20
    (INF, -0.26, None),
    (1.6438, 0.5332, L1, -1.1939, 3.3515e-02, -1.3496e-01, 1.0344e+00, -4.6665e+00, 1.2295e+01, -1.9793e+01, 1.9021e+01, -1.0053e+01, 2.2464e+00),
    (3.917, 0.2445, None, -58.922, 6.8748e-02, 1.0533e-02, -1.283e+00, 5.0304e+00, -1.1148e+01, 1.4362e+01, -1.0541e+01, 4.0465e+00, -6.1154e-01),
    (-10.3252, 0.22, L2, 94.2597, -6.5808e-02, 1.4124e-01, -1.1196e+00, 4.2754e+00, -9.6897e+00, 1.2754e+01, -8.8351e+00, 2.6353e+00, -1.2329e-01),
    (-20.9459, 0.2287, None, 88.3212, -8.7968e-02, -1.8733e-01, 8.4501e-01, -2.0418e+00, 2.5427e+00, -1.4413e+00, 4.8103e-01, -4.7206e-01, 2.5968e-01),
    (5.0509, 0.468, L3, -22.3665, -1.8425e-01, 1.1686e-01, -1.1895e+00, 2.7016e+00, -3.3127e+00, 5.5505e-02, 4.1848e+00, -3.6948e+00, 1.0036e+00),
    (-11.8626, 0.2724, None, 5.3073, -1.1945e-01, 2.4789e-02, -1.4415e-01, -9.3056e-01, 3.9794e+00, -7.2512e+00, 7.3398e+00, -3.8651e+00, 8.1989e-01),
    (-1.3035, 0.536, L4, 0.0376, 4.5695e-02, 5.0535e-02, -5.1097e-02, -1.0897e-01, 2.1916e-01, 3.5354e-01, -7.3176e-01, 4.2109e-01, -8.0765e-02),
    (-0.7816, 0.1387, None, -2.1663, 2.6163e-01, -1.3026e+00, 3.2006e+00, -5.3286e+00, 6.0371e+00, -4.415e+00, 1.9473e+00, -4.6057e-01, 4.3406e-02),
    (-469, 0.65, L5, -99, 3.7527e-01, -1.3561e+00, 2.5635e+00, -3.2508e+00, 2.7666e+00, -1.5504e+00, 5.4698e-01, -1.0963e-01, 9.4761e-03),
    (1.2713, 0.4382, None, -4.5309, -9.1244e-02, 5.7211e-02, -3.0159e-02, 8.4017e-03, 3.5135e-04, -1.0458e-03, 2.9475e-04, -3.0063e-05, 6.2041e-07),
    (INF, 0.21, (1.52, 64.2)),
    (INF, 0.1616, None),
]  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


def build(rows, epd):
    lens = Optic("US12320959B2/example-9")
    lens.surfaces.add(index=0, thickness=INF)
    for i, (radius, thickness, glass, *shape) in enumerate(rows, start=1):
        extra = {}
        if shape:
            conic, *terms = shape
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
            is_stop=i == 1,
            **extra,
        )
    lens.surfaces.add(index=len(rows) + 1)
    lens.set_aperture("EPD", epd)
    lens.fields.set_type("angle")
    lens.fields.add(y=0)
    lens.wavelengths.add(D, is_primary=True)
    return lens


out = {"f": value(build(ROWS, EPD).paraxial.f2())}
for number in range(1, 6):
    first = 2 * number - 1  # position in ROWS
    out[f"f_element{number}"] = value(build(ROWS[first : first + 2], 0.1).paraxial.f2())
print(json.dumps(out))
