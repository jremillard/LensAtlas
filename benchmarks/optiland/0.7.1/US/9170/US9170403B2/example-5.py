"""US9170403B2/example-5: miniature camera lens, 5 elements, 2.72 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 3
EPD = 2.72 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius, thickness, (index, Abbe number)
    (1.41157, 0.409, (1.53391, 55.89)),  # 1
    (7.83316, 0.047, None),
    (INF, 0.302, None),  # 3: stop
    (-9.63921, 0.295, (1.63351, 23.63)),
    (5.35683, 0.115, None),  # 5
    (2.26814, 0.213, (1.53391, 55.89)),
    (3.21544, 0.223, None),
    (6.20415, 0.602, (1.54488, 54.87)),
    (-0.78285, 0.112, None),
    (-2.66338, 0.417, (1.53391, 55.89)),  # 10
    (0.80756, 0.47, None),
    (INF, 0.11, (1.51633, 64.14)),
    (INF, 0.229, None),
]

ASPHERES = {  # surface: K, A3, A4, ... A10
    1: (-0.138536, -5.09509e-03, 2.23507e-01, -2.12393e+00, 8.10613e+00, -1.58666e+01, 1.4638e+01, -3.96423e+00, -1.71535e+00),
    2: (22.8095, -6.61534e-03, -2.29125e-02, -2.48891e-01, -3.03516e-01, 1.84348e+00, -2.46424e+00, -5.54259e-01, 1.62019e+00),
    4: (-2555.08, 1.02185e-01, -1.94069e+00, 9.49459e+00, -3.2976e+01, 7.67101e+01, -1.03945e+02, 7.41775e+01, -2.05387e+01),
    5: (17.2734, 2.55975e-01, -2.50561e+00, 1.01713e+01, -2.92406e+01, 5.48806e+01, -6.26628e+01, 3.8437e+01, -9.50774e+00),
    6: (-1.351986, 1.50364e-01, -1.20517e+00, 4.79008e-01, 4.04869e+00, -9.55242e+00, 9.51499e+00, -3.99361e+00, 1.95667e-01),
    7: (3.32953, -1.49361e-02, 3.22945e-01, -6.90963e+00, 2.33051e+01, -4.16833e+01, 4.15293e+01, -2.14324e+01, 4.46431e+00),
    8: (-0.322087, 1.72561e-01, -8.41689e-01, 1.36186e+00, -2.04778e+00, 1.9693e+00, -1.72481e+00, 4.81744e-01, 3.0486e-01),
    9: (-1.216841, 8.93319e-02, 1.24624e-01, -5.98993e-02, 8.83933e-01, -2.6271e+00, 2.6857e+00, -1.12118e+00, 1.678e-01),
    10: (-7.01381, -2.16995e-03, -1.36318e+00, 2.19125e+00, -7.40646e-01, -8.70344e-01, 8.65297e-01, -2.57524e-01, 1.94953e-02),
    11: (-7.46887, 9.70323e-02, -9.20764e-01, 1.33191e+00, -6.98153e-01, -5.32152e-02, 1.8512e-01, -6.10171e-02, 5.52565e-03),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US9170403B2/example-5")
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
