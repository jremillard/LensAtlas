"""US8531578B2/example-17: miniature camera lens, 4 elements, 0.754 mm, f/2.8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 7
EPD = 0.754 / 2.8

ROWS = [  # radius, thickness, (index, Abbe number)
    (13.082, 1.2, (1.83481, 42.72)),  # 1
    (3.673, 2.511, None),
    (2.971, 1.0, (1.53048, 55.72)),
    (0.731, 0.877, None),
    (1.892, 1.845, (1.5834, 30.23)),  # 5
    (-3.516, 0.62, None),
    (INF, 0.504, None),  # 7: stop
    (6.123, 1.444, (1.53048, 55.72)),
    (-0.964, 0.9, None),
    (INF, 0.5, (1.5168, 64.2)),  # 10
    (INF, 0.1, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (-30.0, -1.7303e-02, 2.4328e-03, -2.5632e-04, 1.2614e-05),
    4: (-1.0, 5.1358e-03, -7.2334e-02, 2.5766e-02, -2.9839e-03),
    5: (0.0, 6.3485e-02, -6.7401e-02, 2.5268e-02, -3.8803e-03),
    6: (0.0, 3.8928e-02, -9.393e-03, 5.3611e-03, -3.7946e-03),
    8: (0.0, -1.235e-01, 1.7733e-01, -1.9928e-01, 9.4716e-02),
    9: (-2.0, -1.232e-01, 1.2257e-01, -7.1889e-02, 1.8416e-02),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US8531578B2/example-17")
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
# From surface 9, the last one with power, with the plates as thickness / index.
out["bf"] = paraxial_focus(lens) + sum(t / (glass[0] if glass else 1) for _, t, glass in ROWS[8:-1])
print(json.dumps(out))
