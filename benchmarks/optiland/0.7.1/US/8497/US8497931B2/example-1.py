"""US8497931B2/example-1: miniature camera lens, 4 elements, 3.96 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 3.96 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.15, None),  # 1: stop
    (1.646, 0.53, (1.53368, 55.9)),
    (-8.33, 0.05, None),
    (10.593, 0.35, (1.61421, 25.6)),
    (2.267, 0.8, None),  # 5
    (-2.257, 0.48, (1.53368, 55.9)),
    (-0.833, 0.1, None),
    (-4.983, 0.57, (1.53368, 55.9)),
    (1.485, 0.8, None),
    (INF, 0.3, (1.51633, 64.14)),  # 10
    (INF, 0.1, None),
    (INF, 0.4, (1.5255, 62.5)),
    (INF, 0.16, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    2: (-0.029, -4.96088e-03, -2.12305e-02, -4.11858e-02, 1.63959e-02, -2.68626e-02, -6.01198e-02),
    3: (-0.776, -3.69433e-02, -4.04058e-02, -3.45728e-02, 7.9327e-02, -2.39612e-02, 1.36698e-02),
    4: (45.876, -2.72068e-02, -3.89683e-02, 3.96242e-02, 8.18005e-02, 1.43759e-01, -1.77875e-01),
    5: (-1.376, 5.47671e-02, 7.01884e-03, -3.51228e-02, 1.65287e-01, 1.55254e-02, -4.13544e-01),
    6: (1.042, -8.36153e-02, 1.1075e-02, -1.3744e-02, 4.58138e-03, 3.16333e-02, -6.39653e-02),
    7: (-3.283, -1.64893e-01, 7.81761e-02, -5.64912e-03, 9.85034e-03, -2.35082e-03, -1.67209e-03),
    8: (-1.128, -5.66426e-03, -1.29375e-02, 8.54575e-03, -1.74327e-03, 2.73684e-04, -4.14068e-05),
    9: (-13.339, -7.78939e-02, 2.26253e-02, -7.59608e-03, 1.54265e-03, -2.34215e-04, 1.84758e-05),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US8497931B2/example-1")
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
# From surface 9, the last one with power.
out["bf"] = paraxial_focus(lens) + sum(thickness for _, thickness, _ in ROWS[8:-1])
print(json.dumps(out))
