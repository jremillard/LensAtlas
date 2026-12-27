"""US8654242B2/example-11: miniature camera lens, 5 elements, 3.833 mm, f/2.8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 3.833 / 2.8

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.03, None),  # 1: stop
    (1.934, 0.525, (1.5447, 56.15)),
    (-37.008, 0.05, None),
    (3.471, 0.339, (1.632, 23.41)),
    (1.56, 0.6, None),  # 5
    (9.014, 1.111, (1.48749, 70.24)),
    (-2.214, 0.2, None),
    (-1.779, 0.6, (1.5447, 56.15)),
    (-0.844, 0.067, None),
    (10.678, 0.5, (1.5447, 56.15)),  # 10
    (0.762, 0.6, None),
    (INF, 0.3, (1.51633, 64.14)),
    (INF, 0.306, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    2: (0.3623, 6.7071e-03, 5.5178e-02, -8.7357e-02, 5.8796e-02, 2.0291e-01, -2.4518e-01),
    3: (-30.0, 6.625e-02, 2.7503e-02, -2.0705e-02, 2.0094e-01, -1.7169e-01, 1.016e-02),
    4: (2.7059, -5.8637e-02, 7.7823e-03, 5.8925e-02, 1.3294e-02, -8.7425e-02, 3.4352e-02),
    5: (-3.2629, -1.4587e-03, 2.8697e-02, -2.6139e-02, 4.8164e-02, -4.9823e-02, 1.9406e-02),
    6: (17.979, 3.4082e-05, -1.995e-02, 1.3353e-02, -4.0239e-03, 3.191e-04, 5.6205e-05),
    7: (-0.28581, 5.7976e-03, -4.9262e-03, 3.0226e-04, 1.6568e-03, -1.1105e-03, 2.6265e-04),
    8: (-0.14556, 1.8984e-02, 2.1329e-02, 3.208e-03, -2.2272e-03, -1.4804e-05, 1.0671e-04),
    9: (-4.2877, -9.6319e-02, 5.441e-02, -9.2792e-03, 1.4697e-03, -3.2499e-04, 3.0592e-05),
    10: (-30.0, -1.1169e-01, 1.7419e-02, 1.7969e-03, -8.6342e-04, 2.1733e-04, -2.5652e-05),
    11: (-5.155, -5.7994e-02, 1.7237e-02, -4.2663e-03, 6.3222e-04, -4.4364e-05, 9.3895e-07),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US8654242B2/example-11")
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
