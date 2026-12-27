"""US7420609B2/example-3: miniature camera lens, 3 elements, 4.41 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 3
EPD = 4.41 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius, thickness, (index, Abbe number)
    (2.109, 1.15, (1.5318, 56)),  # 1
    (4.408, 0.27, None),
    (INF, 0.76, None),  # 3: stop
    (-1.876, 1.35, (1.5318, 56)),
    (-1.008, 0.1, None),  # 5
    (6.557, 0.82, (1.583, 30)),
    (1.644, 0.38, None),
    (INF, 0.5, (1.583, 30)),
    (INF, 1.272821, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    1: (0.99764, -2.398e-03, -1.1126e-03, 7.9193e-04, 4.5128e-04, -5.1195e-04),
    2: (2.2332, -7.2924e-03, 5.6445e-02, -8.5386e-02, 1.3287e-03, 0.0),
    4: (-0.0374, -1.1489e-02, -1.2853e-01, 1.5021e-01, -2.7677e-02, 0.0),
    5: (-2.6284, -1.3746e-01, 5.858e-02, -2.9805e-02, 7.7157e-03, 1.8091e-04),
    6: (-100.0, -5.3243e-02, 2.0895e-02, -2.4899e-03, -1.8375e-04, 3.051e-05),
    7: (-1.0581, -5.7551e-02, 1.2551e-02, -1.317e-03, 1.867e-05, -1.9949e-07),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US7420609B2/example-3")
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
