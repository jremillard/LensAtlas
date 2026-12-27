"""US8576501B2/example-19: miniature camera lens, 6 elements, 1.01 mm, f/2.83. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 7
EPD = 1.01 / 2.83

ROWS = [  # radius, thickness, (index, Abbe number)
    (10.286, 0.9, (1.83481, 42.72)),  # 1
    (2.3, 1.638, None),
    (38.903, 0.8, (1.53048, 55.72)),
    (0.812, 0.416, None),
    (1.623, 1.392, (1.632, 23.41)),  # 5
    (-4.562, 0.561, None),
    (INF, 0.132, None),  # 7: stop
    (6.361, 0.921, (1.53048, 55.72)),
    (-1.232, 0.171, None),
    (-1.225, 0.8, (1.632, 23.41)),  # 10
    (-3.876, 0.1, None),
    (3.352, 0.8, (1.53048, 55.72)),
    (-3.49, 1.4, None),
    (INF, 0.5, (1.5168, 64.2)),
    (INF, 0.1, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    3: (291.36, -3.1371e-02, 2.2308e-03, 5.2741e-04, -1.5873e-05, -1.1768e-05),
    4: (-2.0, 1.758e-02, -1.7156e-02, -3.7365e-03, -5.6654e-03, 2.7674e-03),
    5: (-1.0, 3.8489e-02, 7.7933e-03, -7.6891e-03, -2.8251e-03, 0.0),
    6: (-1.0, 4.9059e-02, 2.021e-02, -8.2269e-04, -1.0916e-02, 0.0),
    8: (-1.0, 2.0052e-02, -1.8626e-01, -4.0585e-01, 4.0853e-01, 0.0),
    9: (-1.0, 8.8455e-02, -2.7312e-01, -2.4511e-01, 2.9471e-01, 0.0),
    10: (-1.0, 6.2956e-02, -1.5499e-01, -2.872e-01, 4.2477e-01, 0.0),
    11: (-1.0, -1.0227e-01, 3.3583e-02, 2.6008e-02, -1.4902e-02, 0.0),
    12: (-1.0, 1.1593e-02, 4.0494e-03, -1.0841e-03, 5.4889e-04, -1.1743e-03),
    13: (-1.54212, 1.7965e-01, -3.1584e-02, 8.052e-04, -9.2598e-05, -1.0121e-04),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US8576501B2/example-19")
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
# From surface 13, the last one with power, with the plates as thickness / index.
out["bf"] = paraxial_focus(lens) + (
    sum(t / (glass[0] if glass else 1) for _, t, glass in ROWS[12:-1])
)
print(json.dumps(out))
