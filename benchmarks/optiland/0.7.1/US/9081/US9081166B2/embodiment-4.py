"""US9081166B2/embodiment-4: camera lens, 10 elements, 1 mm, f/1.46. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 10
EPD = 1 / 1.46

ROWS = [  # radius, thickness, (index, Abbe number)
    (0.5763, 0.1603, (1.713, 53.9)),  # 1
    (4.0248, 0.0024, None),
    (0.7508, 0.0959, (1.713, 53.9)),
    (-15.904, 0.023, (1.76182, 26.6)),
    (0.5845, 0.0202, None),  # 5
    (0.7124, 0.017, (1.69384, 53.1)),
    (0.9065, 0.0303, None),
    (1.2714, 0.0182, (1.48749, 70.4)),
    (0.4086, 0.1698, None),
    (INF, 0.0623, None),  # 10: stop
    (0.7752, 0.0469, (1.59349, 67)),
    (-1.7151, 0.0181, None),
    (-2.4585, 0.0146, (1.61035, 57.9)),
    (0.4602, 0.0747, None),
    (0.4001, 0.1529, (1.48749, 70.4)),  # 15
    (0.4697, 0.0173, None),
    (0.6144, 0.176, (1.8208, 42.7)),
    (-0.854, 0.0714, None),
    (-0.3446, 0.0146, (1.76182, 26.6)),
    (-1.7652, 0.136073, None),  # 20
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    6: (0.0, -1.54943e+00, 8.20887e+00, -7.0566e+02, 1.71375e+04, -2.02551e+05, 9.29483e+05),
    13: (0.0, 1.37811e+00, 1.79304e+02, -1.36859e+04, 3.9981e+05, -4.15966e+06, 0.0),
    14: (0.0, 1.19153e-01, 2.39605e+02, -1.94738e+04, 6.34597e+05, -7.33098e+06, 0.0),
    17: (0.0, -5.12323e-02, -7.94354e+01, 3.69661e+03, -8.12533e+04, 6.49584e+05, 0.0),
    18: (0.0, -1.20989e+00, -1.16894e+02, 3.99049e+03, -7.74948e+04, 5.72833e+05, 0.0),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US9081166B2/embodiment-4")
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
