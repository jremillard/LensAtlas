"""US9323029B2/example-2: miniature camera lens, 6 elements, 5.22 mm, f/2.05. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 5.22 / 2.05

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.16227, None),  # 1: stop
    (2.30002, 0.76823, (1.54488, 54.867)),
    (-36.5213, 0.05302, None),
    (5.45991, 0.25695, (1.6335, 23.618)),
    (2.56789, 0.64716, None),  # 5
    (16.72423, 0.4853, (1.54488, 54.867)),
    (25.10519, 0.32069, None),
    (28.76657, 0.36366, (1.54488, 54.867)),
    (-2.6404, 0.094, None),
    (-1.75015, 0.4934, (1.6335, 23.618)),  # 10
    (-2.07249, 0.60613, None),
    (24.99252, 0.84431, (1.54488, 54.867)),
    (1.8605, 0.5193, None),
    (INF, 0.27263, (1.51633, 64.141)),
    (INF, 0.47056, None),  # 15
]

ASPHERES = {  # surface: K, A4, A5, ... A14
    2: (0.3095166, -1.2447951e-02, 8.5352142e-03, 3.3629354e-03, -1.5138527e-01, 6.5026793e-01, -1.2562453e+00, 1.1218439e+00, -2.6168086e-01, -2.8800319e-01, 2.1618223e-01, -4.3866994e-02),
    3: (8.0720329, -1.5362517e-01, 4.6625214e-01, -2.4999412e+00, 8.652992e+00, -1.5038737e+01, 1.1992391e+01, 5.4727245e-01, -9.7418531e+00, 8.5513811e+00, -3.3049175e+00, 5.0321622e-01),
    4: (-22.341937, -2.0080661e-01, 6.6870215e-02, 3.9330094e-01, -2.378497e-01, -1.256593e-01, -6.1906542e-02, 1.9310267e-01, -9.5319273e-02, 1.5245115e-01, -1.661181e-01, 5.2885732e-02),
    5: (-8.1610948, -6.5599294e-02, 5.2557825e-02, 1.0894555e-01, -3.5570373e-02, -9.7827213e-02, 3.2847944e-02, 1.7805989e-02, 2.9337963e-02, -3.7587763e-02, 1.1111709e-02, -5.5010293e-04),
    6: (7.4260955, -1.1075503e-01, 1.9837458e-01, -2.8524466e-01, -2.2546628e-02, 5.4288964e-01, 7.1465249e-02, -2.2249763e+00, 3.6234216e+00, -2.6781318e+00, 9.6823851e-01, -1.3818648e-01),
    7: (-91.956237, -1.7239464e-01, 2.7136694e-01, -2.7568406e-01, -6.7045215e-02, 1.1421109e-01, 6.5867273e-01, -1.2129957e+00, 6.4690933e-01, 8.7008966e-02, -1.8638519e-01, 4.5370337e-02),
    8: (99.0, -7.3056993e-02, -1.7373811e-01, 6.6927971e-01, -1.9385013e+00, 3.2154541e+00, -2.2789978e+00, -5.6524077e-01, 2.2150445e+00, -1.6541113e+00, 5.6669563e-01, -7.8160525e-02),
    9: (0.5164298, 2.1903393e-02, 1.5794629e-01, -1.8806388e-01, -4.6468332e-01, 1.2177776e+00, -1.2072675e+00, 5.4932585e-01, 2.5738979e-02, -1.5323942e-01, 6.5030992e-02, -8.974464e-03),
    10: (-4.0157435, 1.025072e-01, 2.1202886e-01, -2.9179397e-01, -1.5249764e-01, 2.6982005e-01, -5.9058199e-02, -9.0412044e-04, -2.9760288e-02, 2.0829141e-02, -4.3969599e-03, 2.2382844e-04),
    11: (-0.89990244, 1.1006104e-01, 6.7553347e-02, -9.6260784e-02, -3.4721686e-02, 3.4909019e-02, -3.9578971e-03, 2.5072851e-02, -2.9333712e-02, 1.2632008e-02, -2.4266404e-03, 1.759154e-04),
    12: (9.689633, -9.517469e-02, 3.5083247e-02, 4.1025369e-03, -7.5361567e-03, 2.3229303e-04, 2.1825379e-03, -1.0074721e-04, -5.3646977e-04, 1.9075522e-04, -2.3322504e-05, 8.4287851e-07),
    13: (-6.8744527, -5.6858313e-02, 3.2805303e-02, -8.1121962e-03, 4.852015e-04, 1.4584028e-04, -2.6077397e-05, 7.3451113e-08, -1.6483868e-06, 8.0219012e-07, -1.2955793e-07, 7.5365116e-09),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US9323029B2/example-2")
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
# From surface 13, the last one with power, with the plates as thickness / index.
out["bf"] = paraxial_focus(lens) + (
    sum(t / (glass[0] if glass else 1) for _, t, glass in ROWS[12:-1])
)
print(json.dumps(out))
