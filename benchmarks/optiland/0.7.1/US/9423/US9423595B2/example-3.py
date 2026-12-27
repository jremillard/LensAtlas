"""US9423595B2/example-3: miniature camera lens, 7 elements, 7.849 mm, f/2.18. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 4
EPD = 7.849 / 2.18

ROWS = [  # radius, thickness, (index, Abbe number)
    (3.97, 1.06, (1.6893, 53.08)),  # 1
    (15.41312, 0.719, (1.99754, 20.51)),
    (8.70817, 0.192, None),
    (INF, 0.165, None),  # 4: stop
    (13.52495, 0.602, (1.54492, 55.89)),  # 5
    (64.35458, 0.832, None),
    (-43.7313, 0.601, (1.6417, 22.45)),
    (17.99866, 0.15, None),
    (-15.08505, 1.631, (1.54492, 55.89)),
    (-3.3122, 0.15, None),  # 10
    (81.89429, 1.173, (1.6417, 22.45)),
    (15.30137, 0.384, None),
    (6.40945, 1.126, (1.53409, 55.87)),
    (2.44877, 0.9, None),
    (INF, 0.25, (1.51633, 64.14)),  # 15
    (INF, 0.423, None),
]

ASPHERES = {  # surface: K, A3, A4, ... A10
    1: (-7.332761, -3.5000089e-03, 2.5257102e-02, -1.8495396e-02, 1.7083621e-02, -1.246007e-02, 5.3813623e-03, -1.224274e-03, 1.1480276e-04),
    2: (6.1306346, 1.6036162e-03, -1.8490699e-02, 3.5786255e-02, -4.2781526e-02, 3.0212287e-02, -1.1894055e-02, 2.2447885e-03, -1.2849573e-04),
    3: (0.9225365, 1.8214005e-03, -2.2339093e-02, 5.9869785e-02, -9.7009678e-02, 9.0484536e-02, -4.8260808e-02, 1.3482846e-02, -1.4861247e-03),
    5: (-9.4848927, 5.882098e-03, -2.9118947e-02, 3.7349522e-02, -3.9048829e-02, 1.8951961e-02, 8.224319e-04, -4.5418865e-03, 1.2927061e-03),
    6: (48.999997, -7.4879784e-03, 2.9056529e-02, -1.0505924e-01, 1.585025e-01, -1.429441e-01, 7.561838e-02, -2.1756024e-02, 2.5984816e-03),
    7: (36.015616, -1.5899544e-02, 9.9110363e-03, -4.5544596e-02, 2.5378269e-02, 1.5282475e-03, -1.0370494e-02, 4.6922932e-03, -6.921905e-04),
    8: (42.017219, -1.5249171e-02, -1.7763269e-02, -7.75876e-03, 1.7441948e-02, -1.5514577e-02, 8.1312086e-03, -2.584943e-03, 3.8284686e-04),
    9: (-8.3589219, -3.1240215e-04, -3.3288637e-02, 2.0672444e-02, -1.9890402e-03, 4.3826529e-04, -1.9068016e-03, 8.8524231e-04, -1.2073408e-04),
    10: (-0.919469322, -2.3824914e-03, -1.5715162e-02, 1.1581208e-02, -9.7586174e-04, -1.1707385e-03, 1.1488482e-04, 1.296967e-04, -2.5473969e-05),
    11: (-44.291404, -9.1849524e-03, 1.8841957e-03, 2.6819618e-03, -3.062213e-03, 6.4258304e-04, 2.356932e-05, -7.1772198e-05, 1.4984514e-05),
    12: (-39.606341, -1.1137626e-02, 4.3465699e-03, -7.9875711e-04, -4.1675321e-04, 4.6675635e-05, -1.4794318e-05, 1.1474217e-05, -1.4603824e-06),
    13: (-2.1796329, -3.4083948e-03, -6.8035074e-02, 2.8265472e-02, -1.6674185e-03, -1.0830565e-03, 2.5014968e-04, -2.041397e-05, 5.4999935e-07),
    14: (-5.7804443, 8.113929e-04, -3.0233462e-02, 1.4040408e-02, -1.9445872e-03, -3.2112076e-04, 1.4329854e-04, -1.7787356e-05, 7.7314284e-07),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US9423595B2/example-3")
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
# From surface 14, the last one with power, with the plates as thickness / index.
out["bf"] = paraxial_focus(lens) + (
    sum(t / (glass[0] if glass else 1) for _, t, glass in ROWS[13:-1])
)
print(json.dumps(out))
