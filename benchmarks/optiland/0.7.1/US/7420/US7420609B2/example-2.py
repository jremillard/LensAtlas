"""US7420609B2/example-2: miniature camera lens, 3 elements, 3.56 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 3
EPD = 3.56 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius, thickness, (index, Abbe number)
    (1.711, 0.9, (1.5318, 56)),  # 1
    (9.269, 0.25, None),
    (INF, 0.46, None),  # 3: stop
    (-1.167, 0.98, (1.5318, 56)),
    (-0.748, 0.1, None),  # 5
    (26.83, 0.65, (1.583, 30)),
    (1.453, 1.485046, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    1: (0.39466, -1.2079e-02, -1.2057e-02, 1.0097e-02, -1.313e-02, -1.3131e-03),
    2: (-5.0161, -2.1126e-02, -2.2793e-03, -8.4925e-02, 8.1561e-02, -2.0674e-02),
    4: (-0.11669, -8.9955e-02, -4.2579e-01, 4.545e-01, -3.4676e-02, -1.9504e-12),
    5: (-2.9889, -3.228e-01, 2.5266e-01, -1.9425e-01, 7.7611e-02, 6.3548e-03),
    6: (100.0, -8.857e-02, 5.4138e-02, -1.1331e-02, -6.029e-04, 2.8396e-04),
    7: (-1.61, -8.8969e-02, 2.4322e-02, -3.9028e-03, 3.0577e-04, -4.0629e-05),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US7420609B2/example-2")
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
