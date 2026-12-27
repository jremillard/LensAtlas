"""US9323029B2/example-4: miniature camera lens, 6 elements, 5.16 mm, f/2.05. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 5.16 / 2.05

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.16227, None),  # 1: stop
    (2.38729, 0.76432, (1.54488, 54.867)),
    (-29.45298, 0.07746, None),
    (9.18262, 0.33504, (1.6335, 23.618)),
    (3.10392, 0.52092, None),  # 5
    (9.3343, 0.48308, (1.54488, 54.867)),
    (25.08432, 0.42903, None),
    (-32.79328, 0.40753, (1.54488, 54.867)),
    (-2.27847, 0.1096, None),
    (-1.38237, 0.39383, (1.6335, 23.618)),  # 10
    (-1.59905, 0.60878, None),
    (29.44261, 0.79263, (1.54488, 54.867)),
    (1.83814, 0.5193, None),
    (INF, 0.27263, (1.51633, 64.141)),
    (INF, 0.47769, None),  # 15
]

ASPHERES = {  # surface: K, A4, A5, ... A14
    2: (0.3095166, -9.3579369e-03, -4.7344112e-02, 3.338913e-01, -1.2052413e+00, 2.5503832e+00, -3.1740075e+00, 2.0048261e+00, -1.0934889e-01, -6.8869315e-01, 4.0553464e-01, -7.5697228e-02),
    3: (8.0720329, -9.3280903e-02, 1.5953377e-01, -1.2505416e+00, 5.4336125e+00, -1.0711246e+01, 9.7773785e+00, -7.9322445e-01, -7.1155719e+00, 6.9926102e+00, -2.8866847e+00, 4.6219992e-01),
    4: (-22.341937, -1.9820245e-01, 5.6784048e-01, -2.0899291e+00, 5.0149685e+00, -3.4917952e+00, -9.6099867e+00, 2.7774158e+01, -3.3535418e+01, 2.2383588e+01, -8.0735207e+00, 1.2338056e+00),
    5: (-8.1610948, -6.2708016e-02, 5.0624337e-02, 7.9894278e-02, -5.1220691e-02, 1.566882e-02, -7.9836866e-02, 5.9504761e-02, 2.0520145e-02, -3.0697005e-02, 6.6014112e-03, 4.6194701e-04),
    6: (7.4260955, -1.0845072e-01, 1.604073e-01, -1.9065838e-01, -2.3659177e-01, 9.2193203e-01, -3.1816034e-01, -2.0262492e+00, 3.5853948e+00, -2.6688879e+00, 9.5572153e-01, -1.3420223e-01),
    7: (-2042.4228, -1.436357e-01, 3.2383629e-01, -4.3661578e-01, -1.9097556e-01, 1.5422709e+00, -2.9279328e+00, 3.7123935e+00, -3.4267049e+00, 2.1044367e+00, -7.3855704e-01, 1.0984399e-01),
    8: (99.0, -1.131072e-01, 1.0149611e-01, 1.322634e-01, -9.2251949e-01, 1.645711e+00, -1.0993762e+00, -4.6092974e-01, 1.3389923e+00, -9.75799e-01, 3.2800162e-01, -4.3676906e-02),
    9: (0.5164298, -1.3448694e-01, 3.4737196e-01, 5.0015576e-01, -2.3550564e+00, 3.4797798e+00, -2.7365384e+00, 5.317668e-01, 1.2321314e+00, -1.2534302e+00, 4.8454885e-01, -6.9056597e-02),
    10: (-4.0157435, -7.7997113e-02, 4.4010686e-01, -1.8536645e-01, -3.9874046e-01, 2.527472e-01, -4.6849048e-02, 1.6098861e-01, -8.9159209e-02, -5.7915268e-02, 5.3055925e-02, -1.0420119e-02),
    11: (-0.89990244, 1.3912448e-01, 7.0139525e-02, -1.1808315e-01, -3.0112619e-02, 2.8258816e-02, 2.5289271e-02, -1.1201995e-02, -6.1696497e-03, 4.1773216e-03, -7.5350634e-04, 3.6646076e-05),
    12: (9.689633, -7.9897793e-02, 1.6334613e-02, 1.0152446e-02, -5.3479348e-03, -2.2813585e-05, 9.8346132e-04, -1.3006614e-04, -4.5876312e-05, -1.7849284e-05, 1.1076779e-05, -1.2102381e-06),
    13: (-6.8744527, -5.8117228e-02, 3.4823424e-02, -8.6500946e-03, 1.1459502e-04, 4.1744488e-04, -9.0000887e-05, -1.0829071e-05, 1.0648595e-05, -2.9653175e-06, 4.192417e-07, -2.4642477e-08),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US9323029B2/example-4")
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
