"""US9568711B2/example-4: miniature camera lens, 5 elements, 4.38 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 4.38 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.2, None),  # 1: stop
    (1.578, 0.65, (1.54488, 54.87)),
    (-5.5484, 0.05, None),
    (43.0, 0.31, (1.63351, 23.63)),
    (3.1273, 0.52, None),  # 5
    (-23.7349, 0.33, (1.63351, 23.63)),
    (12.0186, 0.28, None),
    (-3.1242, 1.01, (1.54488, 54.87)),
    (-1.1474, 0.3, None),
    (-2.9268, 0.45, (1.54488, 54.87)),  # 10
    (1.6899, 0.31, None),
    (INF, 0.34, (1.567, 37.8)),
    (INF, 0.28, None),
]

ASPHERES = {  # surface: K, A3, A4, ... A16
    2: (-1.17467056, -5.311656e-02, 4.9355381e-01, -3.3247064e+00, 2.0705444e+01, -1.0773406e+02, 4.1469676e+02, -1.1511283e+03, 2.326508e+03, -3.4558363e+03, 3.7540952e+03, -2.906255e+03, 1.5160992e+03, -4.7608275e+02, 6.773873e+01),
    3: (-32.57815, -6.7343416e-02, 4.2104595e-01, -7.7735971e-01, -7.3795147e-01, 4.4114101e+00, -4.5711948e+00, -1.9030956e+00, 4.6328123e+00, -6.0257669e-01, 3.5588444e+00, -1.2503176e+01, 1.2359142e+01, -4.9202696e+00, 6.331292e-01),
    4: (-0.999999979497, -4.8285773e-03, 8.9375546e-02, -1.6881356e-01, 5.3520389e+00, -4.2983759e+01, 1.8618436e+02, -5.2603081e+02, 1.0535385e+03, -1.5466477e+03, 1.6649007e+03, -1.2783936e+03, 6.6042111e+02, -2.0471387e+02, 2.8619058e+01),
    5: (-0.76603626, 6.2966079e-02, -3.9838763e-01, 1.4269881e+00, -2.4436265e+00, 9.4625508e-01, 4.2159426e+00, -6.3162309e+00, 1.8949967e+00, 6.1252745e-02, 3.8365637e+00, -3.8472352e+00, -9.0540861e-01, 2.595913e+00, -8.5270172e-01),
    6: (-1074728.0, -1.2274269e-01, 5.1591978e-01, -2.3965251e+00, 4.076452e+00, -1.4720642e+00, -5.9227975e+00, 8.8615872e+00, -1.9235179e+00, -2.7759126e+00, -2.4210174e+00, 6.9729391e+00, -4.3922374e+00, 9.1681448e-01, -7.7163898e-02),
    7: (63.934996, 8.4711794e-03, -3.8352307e-01, 2.4283318e+00, -1.4145653e+01, 5.7077279e+01, -1.6574719e+02, 3.5345618e+02, -5.5578122e+02, 6.4208056e+02, -5.3707499e+02, 3.1584491e+02, -1.2359148e+02, 2.8829983e+01, -3.0412171e+00),
    8: (-1.19759307, -5.3099543e-02, 1.407014e-01, 3.4814347e-01, -3.8781465e+00, 1.5207278e+01, -3.9220165e+01, 7.2940966e+01, -1.0003591e+02, 1.0121973e+02, -7.4708891e+01, 3.9298635e+01, -1.404457e+01, 3.0678746e+00, -3.0780122e-01),
    9: (-1.52185119, -3.6432294e-02, 2.8864268e-01, -5.0013615e-01, 2.3963613e+00, -8.7947488e+00, 2.0292226e+01, -3.2580762e+01, 3.8293573e+01, -3.3288895e+01, 2.109562e+01, -9.4257519e+00, 2.8010119e+00, -4.952669e-01, 3.934634e-02),
    10: (-3.1144206, -6.8601406e-02, 3.0235716e-01, -7.7033344e-01, 1.8300827e+00, -3.7770434e+00, 6.0470378e+00, -7.1864414e+00, 6.2262795e+00, -3.8873171e+00, 1.7230125e+00, -5.275558e-01, 1.0590284e-01, -1.2527048e-02, 6.6148335e-04),
    11: (-0.906770053, 1.474236e-02, -6.4198807e-01, 1.0181693e+00, -1.197647e+00, 1.5634491e+00, -2.0978932e+00, 2.2571046e+00, -1.774055e+00, 1.0004228e+00, -4.0107087e-01, 1.1182906e-01, -2.0653092e-02, 2.2729718e-03, -1.1261623e-04),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US9568711B2/example-4")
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
# From surface 11, the last one with power, with the plates as thickness / index.
out["bf"] = paraxial_focus(lens) + (
    sum(t / (glass[0] if glass else 1) for _, t, glass in ROWS[10:-1])
)
print(json.dumps(out))
