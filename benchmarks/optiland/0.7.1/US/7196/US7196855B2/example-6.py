"""US7196855B2/example-6: miniature camera lens, 3 elements, 4.298 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1  # not given in the patent
EPD = 4.298 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius, thickness, (index, Abbe number)
    (2.433, 1.12, (1.58313, 59.4)),  # 1: stop
    (-14.773, 0.74, None),
    (-1.224, 0.8, (1.607, 27)),
    (-2.926, 0.1, None),
    (1.473, 1.18, (1.525, 56)),  # 5
    (2.263, 0.47, None),
    (INF, 0.3, (1.51633, 64.1)),
    (INF, 0.2, None),
    (INF, 0.45, (1.51633, 64.1)),
    (INF, 0.508385, None),  # 10
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    1: (5.47631, -5.88427e-02, -1.0149e-01, 3.2943e-01, -6.5699e-01, 0.0),
    2: (-49.973, -3.98723e-02, -8.65969e-02, 5.89891e-02, -5.34386e-02, 0.0),
    3: (-6.30911, -1.5762e-01, 3.95791e-02, -9.27235e-02, 1.10077e-02, -7.06172e-03),
    4: (1.87037, 6.88364e-03, 1.45143e-02, -3.81261e-03, 1.49218e-03, 2.61317e-04),
    5: (-5.33572, -1.05776e-02, 3.5347e-04, 2.38176e-04, -2.25288e-06, -7.62576e-06),
    6: (-4.81074, -3.27214e-02, 6.34048e-03, -1.53677e-03, 2.48125e-04, -1.77393e-05),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US7196855B2/example-6")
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
