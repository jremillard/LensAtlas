"""US9383553B2/example-3: miniature camera lens, 7 elements, 7.126 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 3
EPD = 7.126 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius, thickness, (index, Abbe number)
    (3.91232, 0.794, (1.6893, 53.08)),  # 1
    (9.89903, 0.05, None),
    (INF, 0.15, None),  # 3: stop
    (21.23586, 0.623, (1.63351, 23.63)),
    (8.62192, 0.238, None),  # 5
    (53.0783, 0.565, (1.54492, 55.89)),
    (-12.76496, 0.158, None),
    (13.70121, 0.623, (1.63351, 23.63)),
    (12.87909, 0.79, None),
    (-2.90189, 1.37, (1.54492, 55.89)),  # 10
    (-1.72231, 0.15, None),
    (4.94212, 0.81, (1.63351, 23.63)),
    (2.47494, 0.539, None),
    (23.83331, 0.691, (1.54492, 55.89)),
    (5.96949, 0.762, None),  # 15
    (INF, 0.25, (1.51633, 64.14)),
    (INF, 1.141, None),
]

ASPHERES = {  # surface: K, A3, A4, ... A10
    1: (-3.5466241, -6.9254467e-04, 8.6242045e-03, -1.0193799e-02, 1.4661297e-02, -1.3103615e-02, 5.2845448e-03, -5.8283721e-04, -2.2140701e-04),
    2: (-4.5953646, 8.8507891e-04, -2.1073227e-02, 8.8721533e-03, -1.4937749e-02, 1.6887794e-02, -1.1431342e-02, 4.4059443e-03, -7.8791592e-04),
    4: (-21.08018, 9.3702688e-05, -3.1546875e-02, 9.3420621e-03, -1.5716417e-02, 2.1154896e-02, -9.7034855e-03, 2.3027658e-03, -3.6255069e-04),
    5: (-17.859684, 2.1106329e-03, -3.1837691e-02, 3.3909275e-02, -6.1609137e-02, 6.4192957e-02, -3.9595844e-02, 1.5168355e-02, -2.8529533e-03),
    6: (0.1649951, 1.0899523e-03, -1.1522019e-02, 1.9027739e-02, -3.2429194e-02, 1.3262591e-02, -3.4490645e-03, 9.2809128e-04, -7.5202552e-05),
    7: (25.395787, -2.6411626e-03, -3.0425772e-02, -5.3756394e-02, 1.3824126e-01, -1.3232453e-01, 5.9775599e-02, -1.341338e-02, 1.4420466e-03),
    8: (35.301379, -2.2344844e-03, -7.87718e-02, -1.6190427e-02, 4.9915645e-02, -2.8353965e-02, 6.4379267e-04, 2.5911843e-03, -2.1908622e-04),
    9: (15.081945, -2.5962135e-03, -2.7957055e-02, -2.2440008e-02, 2.7055945e-02, -1.3540269e-02, 4.5782233e-03, -1.1617614e-03, 2.0493591e-04),
    10: (-1.76345529, -1.5349933e-03, 5.6786581e-03, -7.6568677e-03, -3.3597322e-03, 1.2712526e-03, 7.7685406e-04, -6.0206673e-06, -6.5019129e-05),
    11: (-0.71206682, -1.0971488e-03, 4.2116401e-02, -2.2284157e-02, 3.1392298e-04, 3.4846345e-03, -8.5071235e-04, -7.0558497e-05, 5.0571581e-05),
    12: (0.3252638, 2.3273834e-03, -3.0642071e-02, -1.3388347e-03, 4.6885906e-03, -6.6869582e-04, -3.1218258e-04, 4.6930977e-05, 5.401333e-06),
    13: (-7.7460766, -3.5559466e-03, -1.8520034e-02, 3.9679505e-03, 9.859706e-04, -5.4234136e-04, 3.1102388e-05, 1.5759526e-05, -1.9749194e-06),
    14: (11.1636, 4.3037193e-03, -4.4550651e-02, 2.1675867e-02, -2.0299765e-03, -8.4762822e-04, 2.1508676e-04, -1.4375344e-05, 2.5356677e-08),
    15: (-26.723017, 3.5315106e-03, -2.5394332e-02, 1.2960885e-02, -2.1155179e-03, -1.7749649e-04, 1.0728771e-04, -1.4591377e-05, 7.2658843e-07),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US9383553B2/example-3")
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
# From surface 15, the last one with power, with the plates as thickness / index.
out["bf"] = paraxial_focus(lens) + (
    sum(t / (glass[0] if glass else 1) for _, t, glass in ROWS[14:-1])
)
print(json.dumps(out))
