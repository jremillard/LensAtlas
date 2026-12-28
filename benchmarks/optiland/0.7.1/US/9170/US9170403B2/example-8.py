"""US9170403B2/example-8: miniature camera lens, 5 elements, 3.33 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 3.33 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.149, None),  # 1: stop
    (1.44626, 0.43, (1.54488, 54.87)),
    (9.09917, 0.062, None),
    (10.50156, 0.16, (1.63351, 23.63)),
    (3.18152, 0.367, None),  # 5
    (4.81323, 0.309, (1.54488, 54.87)),
    (20.39618, 0.391, None),
    (107.79569, 0.578, (1.54488, 54.87)),
    (-2.42546, 0.634, None),
    (-1.65327, 0.612, (1.54488, 54.87)),  # 10
    (6.8489, 0.15, None),
    (INF, 0.145, (1.51633, 64.14)),
    (INF, 0.156, None),
]

ASPHERES = {  # surface: K, A3, A4, ... A16
    2: (-1.940997, -8.81017e-02, 2.1588e-01, 5.10344e+00, -4.78642e+01, 2.01713e+02, -4.78975e+02, 6.81175e+02, -7.38152e+02, 1.27084e+03, -2.65405e+03, 3.5309e+03, -2.56044e+03, 8.78743e+02, -8.85094e+01),
    3: (-2335.67, -2.532e-01, 3.32268e+00, -2.44761e+01, 1.03414e+02, -2.7499e+02, 4.37917e+02, -3.28475e+02, -8.24159e+00, -4.88241e+01, 6.09161e+02, -7.16039e+02, 1.09272e+02, 2.55483e+02, -1.17518e+02),
    4: (-3393.98, -1.63795e-01, 2.10354e+00, -1.59846e+01, 6.00963e+01, -1.29109e+02, 1.65326e+02, -1.58836e+02, 3.17996e+02, -6.77327e+02, 4.55783e+02, 8.32175e+02, -1.84652e+03, 1.35931e+03, -3.64929e+02),
    5: (-0.9056955, 1.07554e-01, -1.45344e+00, 8.32648e+00, -3.17066e+01, 7.513e+01, -9.47717e+01, 6.34434e+01, -6.78425e+01, 1.00562e+02, 4.81186e+01, -2.96524e+02, 2.86922e+02, -8.98052e+01, -4.38958e-01),
    6: (8.29015, 1.6827e-01, -9.44711e-01, 1.46948e-01, 8.13773e+00, -2.65212e+01, 3.42236e+01, -6.98426e+00, -3.11075e+01, 3.76649e+01, -1.7148e+01, -1.46146e+01, 4.38797e+01, -3.95384e+01, 1.24043e+01),
    7: (366.326, 5.49083e-01, -5.58939e+00, 2.70361e+01, -7.58354e+01, 1.13708e+02, -6.71109e+01, -2.48665e+00, -1.0374e+02, 3.0271e+02, -2.08672e+02, -1.51829e+02, 3.11798e+02, -1.75363e+02, 3.45475e+01),
    8: (8522.85, 2.36498e-01, -2.06007e+00, 9.08512e+00, -2.412e+01, 3.38552e+01, -1.47423e+01, -1.87561e+01, 1.38743e+01, 2.08066e+01, -1.59062e+01, -2.43986e+01, 3.62527e+01, -1.70035e+01, 2.73755e+00),
    9: (-19.2308, -2.80269e-01, 1.18996e+00, -3.27287e+00, 3.95693e+00, -1.47711e+00, -7.38248e-01, 6.97334e-02, 2.59104e-01, 6.50596e-01, -2.16192e-01, -7.67543e-01, 6.78478e-01, -2.03553e-01, 2.00769e-02),
    10: (-0.136915, 3.02121e-01, -1.08574e+00, 8.06218e-01, 9.1108e-01, -1.82384e+00, 6.29994e-01, 1.46443e-01, 6.48103e-01, -8.06905e-01, -1.13981e-02, 4.24796e-01, -2.71714e-01, 7.79054e-02, -9.38427e-03),
    11: (6.45503, 7.07339e-01, -2.39664e+00, 3.92092e+00, -4.024e+00, 2.54401e+00, -8.13902e-01, -2.04465e-02, 7.9833e-02, 1.47092e-02, -2.26058e-02, 2.58484e-03, 2.41889e-03, -8.65527e-04, 8.71412e-05),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US9170403B2/example-8")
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
