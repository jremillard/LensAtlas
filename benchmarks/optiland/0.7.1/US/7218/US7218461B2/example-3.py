"""US7218461B2/example-3: miniature camera lens, 3 elements, 3.69 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 3
EPD = 3.69 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius, thickness, (index, Abbe number)
    (1.086, 0.9, (1.5318, 56)),  # 1
    (1.817, 0.1, None),
    (INF, 0.44, None),  # 3: stop
    (-1.439, 1.07, (1.5318, 56)),
    (-0.869, 0.64, None),  # 5
    (-1.147, 0.74, (1.583, 30)),
    (-4.48, 0.531882, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    1: (0.33874, -3.6762e-03, -4.5624e-02, 4.7734e-02, 1.7201e-02, -8.0754e-02),
    2: (8.9445, -4.6345e-02, 5.8014e-01, -5.2774e+00, 1.3379e+01, 0.0),
    4: (0.12909, -3.1507e-01, 3.7554e-01, -1.7354e+00, 2.476e+00, 0.0),
    5: (-2.2085, -2.6263e-01, 1.4216e-01, -9.6881e-02, 5.9664e-03, 1.5937e-02),
    6: (-1.4645, 1.0361e-01, -1.9652e-02, 3.3291e-03, -7.2484e-04, 5.8474e-05),
    7: (-50.0, -6.3855e-02, 2.0631e-02, -4.7247e-03, 7.2456e-04, -6.2998e-05),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US7218461B2/example-3")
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
