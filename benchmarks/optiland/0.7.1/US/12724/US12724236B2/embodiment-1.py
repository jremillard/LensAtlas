"""US12724236B2/embodiment-1: miniature camera lens, 8 elements, 6.737 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 3
EPD = 6.737 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius, thickness, (index, Abbe number)
    (2.633, 0.949, (1.5441, 56.115)),  # 1
    (13.464, 0.241, None),
    (INF, -0.202, None),  # 3: stop
    (4.776, 0.319, (1.6714, 19.238)),
    (3.077, 0.515, None),  # 5
    (-22.617, 0.305, (1.5441, 56.115)),
    (-18.532, 0.106, None),
    (20.604, 0.464, (1.588, 28.269)),
    (12.683, 0.078, None),
    (678.454, 0.433, (1.5441, 56.115)),  # 10
    (-18.906, 0.279, None),
    (3.881, 0.406, (1.588, 28.269)),
    (3.816, 0.697, None),
    (35.54, 1.271, (1.5441, 56.115)),
    (-2.413, 0.309, None),  # 15
    (-4.541, 0.73, (1.5343, 55.656)),
    (2.539, 0.428, None),
    (INF, 0.21, (1.5231, 54.49)),
    (INF, 0.646, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    1: (0.001124609, -3.8766e-04, 3.15e-03, -6.77868e-03, 8.119183e-03, -6.24135e-03, 3.02e-03, -8.99e-04, 1.49e-04, -1.06e-05),
    2: (-0.11599151, -3.50569e-02, 6.2719883e-02, -7.654012e-02, 6.5702804e-02, -3.980359e-02, 1.6462646e-02, -4.42e-03, 6.91e-04, -4.78e-05),
    4: (-0.03123039, -3.967789e-02, 5.7246243e-02, -5.6176e-02, 3.8520271e-02, -1.618216e-02, 3.363557e-03, 4.41e-05, -1.51e-04, 1.94e-05),
    5: (0.924016389, -1.23375e-02, 3.333539e-03, 2.0810285e-02, -4.11e-02, 4.2209904e-02, -2.441477e-02, 7.71e-03, -1.11e-03, 3.54e-05),
    6: (158.0531369, 1.133084e-03, -1.9894e-03, -3.84081e-03, 1.400747e-02, -1.921004e-02, 1.51e-02, -6.99e-03, 1.78e-03, -1.94e-04),
    7: (-28.2354821, 2.052102e-03, -5.4756e-03, -4.35029e-03, 2.3273005e-02, -3.41619e-02, 2.71e-02, -1.23e-02, 2.99e-03, -3.02e-04),
    8: (0.0, -1.997905e-02, 1.1078044e-02, -3.075256e-02, 4.6819974e-02, -4.271581e-02, 2.36e-02, -7.72e-03, 1.36e-03, -9.86e-05),
    9: (0.0, -3.408939e-02, 3.8183757e-02, -6.474092e-02, 5.938933e-02, -3.223459e-02, 1.0439821e-02, -1.94e-03, 1.82e-04, -6.02e-06),
    10: (0.0, -5.69004e-03, 4.1383718e-02, -7.6e-02, 6.9499231e-02, -3.724546e-02, 1.22e-02, -2.42e-03, 2.66e-04, -1.25e-05),
    11: (0.0, -6.65415e-03, 1.8665207e-02, -2.052266e-02, 1.2126182e-02, -4.13207e-03, 7.91144e-04, -7.61e-05, 2.52e-06, 3.26e-08),
    12: (-0.70397081, -4.765838e-02, 1.6674732e-02, -6.20285e-03, 8.76772e-04, 3.11413e-04, -2.07e-04, 5.26e-05, -6.86e-06, 3.69e-07),
    13: (-1.61593641, -3.744648e-02, 7.648128e-03, -2.3167e-04, -9.5759e-04, 4.34115e-04, -9.34e-05, 1.11e-05, -6.94e-07, 1.8e-08),
    14: (-153.16308, 1.592706e-03, -1.66953e-03, -1.37281e-03, 1.198558e-03, -4.3998e-04, 8.84e-05, -1.01e-05, 6.07e-07, -1.51e-08),
    15: (-1.11260517, 5.7615767e-02, -2.460601e-02, 6.617841e-03, -1.06308e-03, 1e-04, -4.96e-06, 5e-08, 5.97e-09, -1.93e-10),
    16: (-1.65613898, 1.057411e-03, -1.109585e-02, 3.694549e-03, -5.5774e-04, 4.89e-05, -2.65e-06, 8.76e-08, -1.62e-09, 1.28e-11),
    17: (-9.32240514, -1.738217e-02, 3.071199e-03, -4.4074e-04, 4.55e-05, -3.16e-06, 1.31e-07, -2.69e-09, 1.24e-11, 2.41e-13),
    18: (0.0, -1.997905e-02, 1.1078044e-02, -3.075256e-02, 4.6819974e-02, -4.271581e-02, 2.36e-02, -7.72e-03, 1.36e-03, -9.86e-05),
    19: (0.0, -3.408939e-02, 3.8183757e-02, -6.474092e-02, 5.938933e-02, -3.223459e-02, 1.0439821e-02, -1.94e-03, 1.82e-04, -6.02e-06),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US12724236B2/embodiment-1")
lens.surfaces.add(index=0, thickness=INF)
for i, (radius, thickness, glass) in enumerate(ROWS, start=1):
    extra = {}
    if i in ASPHERES:
        conic, *terms = ASPHERES[i]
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
out["bf"] = paraxial_focus(lens)
print(json.dumps(out))
