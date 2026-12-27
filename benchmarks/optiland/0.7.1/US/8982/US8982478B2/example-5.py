"""US8982478B2/example-5: miniature camera lens, 5 elements, 4.17 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 4.17 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.169, None),  # 1: stop
    (1.621, 0.739, (1.54488, 54.87)),
    (-23.2832, 0.096, None),
    (-25.5476, 0.333, (1.63351, 23.63)),
    (2.9507, 0.266, None),  # 5
    (8.1176, 0.351, (1.53391, 55.89)),
    (-27.7216, 0.474, None),
    (-2.8732, 0.371, (1.63351, 23.63)),
    (-4.0498, 0.146, None),
    (1.144, 0.466, (1.53391, 55.89)),  # 10
    (1.0357, 0.543, None),
    (INF, 0.3, (1.567, 37.8)),
    (INF, 0.72, None),
]

ASPHERES = {  # surface: K, A3, A4, ... A16
    2: (-22.9231, -1.27937e-02, 8.11374e-01, -8.64126e-01, 1.42845e+00, -1.57781e+01, 6.1707e+01, -1.17935e+02, 1.19205e+02, -5.35027e+01, 2.58918e+00, -1.26508e+01, 3.0815e+01, -1.98819e+01, 4.22785e+00),
    3: (-710.668, -2.10854e-02, -2.89761e-03, 3.44642e-01, -1.93221e+00, 4.09952e+00, -3.47969e+00, 1.36836e+00, -5.36454e+00, 1.1085e+01, -6.5124e+00, -2.15179e+00, 2.81761e+00, 2.77105e-01, -5.97777e-01),
    4: (-39.1857, 3.58986e-03, -5.28653e-02, -1.17623e-01, 1.86051e+00, -7.50299e+00, 1.43714e+01, -1.05026e+01, -3.02923e+00, -6.20517e-01, 2.31515e+01, -2.77661e+01, 9.71761e+00, 1.91318e+00, -1.4332e+00),
    5: (-1.41866, 3.6e-02, -2.2246e-01, 6.01738e-01, -8.61234e-01, 5.57675e-01, 5.33932e-01, -1.02669e+00, 7.48665e-01, -1.85802e+00, 3.04653e+00, -1.63537e+00, -3.04747e-01, 6.86326e-01, -2.42177e-01),
    6: (-119.255, -1.85901e-01, 9.45445e-01, -2.6356e+00, 3.7588e+00, -3.25309e+00, 1.54078e+00, -1.49244e+00, 4.96813e+00, -5.93159e+00, -8.73946e-02, 4.80958e+00, -3.48674e+00, 1.15322e+00, -1.85806e-01),
    7: (-1800.91, 2.20958e-02, -1.35764e-01, 8.34778e-01, -1.991e+00, 1.0868e+00, 6.81354e-01, 6.06699e-01, -2.48516e+00, -9.99739e-01, 7.49212e-01, -4.24306e-01, 7.39362e-02, -1.93415e-01, 1.11845e-01),
    8: (-77.1306, -1.63858e-01, 7.2517e-01, -1.07486e+00, 1.18623e+00, -6.9318e-01, -8.9904e-01, 8.96312e-01, 1.01177e+00, -1.16567e+00, -3.3592e-01, 6.9303e-01, -1.66722e-01, -4.63013e-02, 1.83624e-02),
    9: (-21.0585, -3.24824e-02, -4.5845e-01, 1.66788e+00, 2.19835e-01, -7.70028e+00, 1.44667e+01, -1.40305e+01, 9.87611e+00, -8.9855e+00, 1.06707e+01, -9.53721e+00, 5.18911e+00, -1.53801e+00, 1.9073e-01),
    10: (-34.6278, 5.89942e-01, -7.86081e-01, -1.53976e-01, 8.77815e-01, -5.54387e-01, -1.93579e-01, 3.50533e-01, -1.14058e-01, 1.96865e-02, -2.05452e-02, 6.18017e-03, 2.35006e-03, -1.17051e-03, 1.0846e-04),
    11: (-4.49648, 2.45713e-01, -1.39298e+00, 3.47527e+00, -5.43182e+00, 5.00596e+00, -2.42301e+00, 3.0731e-01, 1.43176e-01, 8.79538e-02, -1.39558e-01, 5.22151e-02, -4.83535e-03, -1.24946e-03, 2.34435e-04),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US8982478B2/example-5")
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
