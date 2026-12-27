"""US9575290B2/example-6: miniature camera lens, 5 elements, 3.882 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 3
EPD = 3.882 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius, thickness, (index, Abbe number)
    (1.27528, 0.54, (1.54488, 54.87)),  # 1
    (17.52644, 0.02, None),
    (INF, 0.067, None),  # 3: stop
    (-5.23056, 0.241, (1.63351, 23.63)),
    (6.18832, 0.254, None),  # 5
    (2.89865, 0.241, (1.63351, 23.63)),
    (3.61999, 0.545, None),
    (-5.84879, 0.419, (1.63351, 23.63)),
    (-11.5853, 0.268, None),
    (1.53794, 0.576, (1.54488, 54.87)),  # 10
    (1.20494, 0.528, None),
    (INF, 0.21, (1.51633, 64.14)),
    (INF, 0.339, None),
]

ASPHERES = {  # surface: K, A3, A4, ... A19
    1: (-1.26566761, 5.2928584e-03, -3.3371606e-01, 3.5893523e+00, -1.6386436e+01, 5.2042609e+01, -1.3576637e+02, 2.6162685e+02, -2.3328347e+02, -2.0292305e+02, 6.4878389e+02, -2.9874068e+02, -4.8703897e+02, 6.0738972e+02, -1.9910645e+02, 0.0, 0.0, 0.0),
    2: (12.014267, 2.9996957e-04, -4.318448e-01, 4.1491127e+00, -1.6779846e+01, -6.9187365e+00, 3.7390129e+02, -1.8225134e+03, 4.6465835e+03, -6.5087558e+03, 3.0636326e+03, 5.138791e+03, -9.9352025e+03, 6.8404387e+03, -1.7782544e+03, 0.0, 0.0, 0.0),
    4: (-4.4126539, 3.3237119e-03, -1.9231106e-01, 1.1077077e+00, -2.4798328e+00, 1.230762e+01, -7.808831e+01, 2.6212804e+02, -3.9745136e+02, 1.7610824e+02, -1.6265093e+02, 1.4120754e+03, -2.8410957e+03, 2.3125789e+03, -6.9517849e+02, 0.0, 0.0, 0.0),
    5: (11.109343, -1.3982881e-03, 5.4770443e-02, -7.0125347e-01, 1.3621662e+00, 2.8697444e+01, -2.2141462e+02, 7.2113093e+02, -1.075618e+03, 2.524178e+02, 1.0690867e+03, -1.9044238e+02, -2.3864484e+03, 2.7535589e+03, -9.5381254e+02, 0.0, 0.0, 0.0),
    6: (-9.7144481, -1.2931758e-02, 6.4043141e-02, -4.7485709e+00, 3.6356814e+01, -1.5019428e+02, 3.3013431e+02, -2.8444528e+02, -2.8413345e+02, 9.31054e+02, -8.9877491e+02, 4.732448e+02, -3.5450938e+02, 3.2623456e+02, -1.2076154e+02, 0.0, 0.0, 0.0),
    7: (4.5907113, -1.2075402e-03, -1.7054951e-01, -7.3059192e-01, 2.9551266e+00, -4.5579361e+00, -1.9269084e+00, 1.6327067e+01, -2.5758964e+01, 3.0707011e+01, -3.2716768e+01, 1.2185509e+01, 1.7746431e+01, -1.9563625e+01, 5.3681402e+00, 0.0, 0.0, 0.0),
    8: (14.218008, 2.635777e-01, -4.3393102e+00, 3.1856702e+01, -1.1905975e+02, 2.3320709e+02, -2.1365593e+02, 7.1371164e+01, -2.0014948e+02, 6.3711011e+02, -7.2127615e+02, 4.1418491e+02, -5.2513497e+02, 9.8703633e+02, -9.6138398e+02, 4.6540754e+02, -1.0154652e+02, 6.0007748e+00),
    9: (14.087769, 8.4030778e-04, -3.6266662e-01, 3.7164328e-01, 4.1383409e-01, -9.1172249e-01, 4.4883558e-01, -2.4557562e-01, 4.5482745e-01, -2.7730934e-01, -5.6145707e-02, 9.4111029e-02, 8.0538571e-03, -4.9425494e-02, 4.4128382e-02, -2.511366e-02, 7.3308275e-03, -7.03515e-04),
    10: (-11.1431, -5.6092813e-03, -3.0429758e-01, -1.035314e-01, 6.7032388e-01, -3.727191e-01, -4.679674e-01, 7.1134577e-01, -3.2300603e-01, 1.6780416e-02, 3.5494158e-02, -1.4955387e-02, 5.3641983e-04, 3.1022216e-03, -1.0620467e-03, -3.1244662e-04, 2.212698e-04, -3.13009e-05),
    11: (-5.9526045, 8.0300657e-04, -1.941334e-01, 6.6352658e-02, 8.7668614e-02, -2.421898e-02, -8.1032367e-02, 4.3418689e-02, 2.8178473e-02, -3.0861787e-02, 7.4102151e-03, 8.6209064e-04, -4.0276287e-04, -6.543446e-05, 1.0638051e-04, -8.5803586e-05, 3.1488458e-05, -4.0515e-06),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US9575290B2/example-6")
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
