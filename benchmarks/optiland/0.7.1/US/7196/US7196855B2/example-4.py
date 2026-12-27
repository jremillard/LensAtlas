"""US7196855B2/example-4: miniature camera lens, 3 elements, 4.451 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1  # not given in the patent
EPD = 4.451 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius, thickness, (index, Abbe number)
    (3.796, 1.5, (1.5304, 56)),  # 1: stop
    (-2.602, 0.51, None),
    (-1.115, 1.0, (1.583, 30)),
    (-3.299, 0.25, None),
    (1.592, 1.2, (1.5304, 56)),  # 5
    (2.698, 2.076025, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    1: (-1.7034, -6.3582e-03, -1.2005e-02, 4.6051e-03, -5.78e-03, 0.0),
    2: (1.4401, 7.6501e-03, 6.6607e-03, -1.1452e-02, 2.3315e-03, 0.0),
    3: (-3.2788, -1.4018e-02, 2.3991e-02, -1.2591e-02, -1.0571e-03, 1.2895e-03),
    4: (-1.8023, 1.818e-02, 5.0794e-03, -4.4435e-04, -3.5516e-04, 9.4022e-05),
    5: (-3.8573, 7.5242e-03, -4.0947e-03, 1.9966e-04, -1.5656e-05, 5.3691e-07),
    6: (-1.2933, -1.2226e-02, 1.8232e-04, -6.7207e-04, 1.2108e-04, -6.7354e-06),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US7196855B2/example-4")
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
