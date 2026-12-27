"""US8654457B2/example-10: miniature camera lens, 5 elements, 1.064 mm, f/2.76. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 7
EPD = 1.064 / 2.76

ROWS = [  # radius, thickness, (index, Abbe number)
    (14.14, 0.6, (1.883, 40.8)),  # 1
    (5.65, 3.43, None),
    (7.0, 0.99, (1.531, 56)),
    (1.0, 1.2, None),
    (2.27, 2.28, (1.583, 30.48)),  # 5
    (-9.57, 0.63, None),
    (INF, 0.37, None),  # 7: stop
    (5.04, 1.68, (1.531, 56)),
    (-0.92, 0.1, None),
    (-12.75, 0.6, (1.583, 30.48)),  # 10
    (2.09, 0.59, None),
    (INF, 0.5, (1.564, 47)),
    (INF, 0.561, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (-30.0, -4.04e-03, 2.05e-04, -7.16e-06, 2.99e-07),
    4: (-2.3, 1.16e-01, -3.81e-02, 3.62e-03, 2.7e-04),
    5: (-3.4, 2.2e-02, 2.44e-03, -4.32e-03, 1.27e-03),
    6: (0.0, 1.6e-02, 1.03e-03, 1.56e-03, -1.17e-03),
    8: (0.0, -5.8e-02, 3.49e-02, -2.69e-02, 1.92e-02),
    9: (-2.4, -4.7e-02, -3.35e-02, 1.38e-02, 0.0),
    10: (-20.0, -9.8e-02, -7.98e-03, 5.8e-03, 0.0),
    11: (-19.1, -1.04e-01, 2.28e-02, -7.74e-04, -9.56e-04),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US8654457B2/example-10")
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
# From surface 11, the last one with power, with the plates as thickness / index.
out["bf"] = paraxial_focus(lens) + (
    sum(t / (glass[0] if glass else 1) for _, t, glass in ROWS[10:-1])
)
print(json.dumps(out))
