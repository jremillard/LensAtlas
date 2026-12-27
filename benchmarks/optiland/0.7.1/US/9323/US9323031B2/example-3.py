"""US9323031B2/example-3: wide-angle lens, 7 elements, 2.1 mm, f/2.3. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 11
EPD = 2.1 / 2.3

ROWS = [  # radius, thickness, (index, Abbe number)
    (29.1761, 1.0, (1.7433, 49.33)),  # 1
    (3.7274, 1.55, None),
    (16.6239, 0.7, (1.71299, 53.87)),
    (2.6491, 2.15, None),
    (14.486, 1.65, (1.92286, 18.9)),  # 5
    (-14.486, 0.1, None),
    (4.2133, 0.83, (1.95906, 17.47)),
    (2.4881, 0.23, None),
    (3.1921, 3.24, (1.48749, 70.23)),
    (-3.1921, 0.1, None),  # 10
    (INF, 1.5, None),  # 11: stop
    (4.8218, 2.14, (1.48749, 70.23)),
    (-4.8218, 0.14, None),
    (-3.2829, 1.06, (1.95906, 17.47)),
    (-6.1898, 0.5, None),  # 15
    (INF, 1.0, (1.51633, 64.14)),
    (INF, 1.42, None),
]

ASPHERES = {  # surface: K, A3, A4, ... A10
    1: (0.0, 1.102807e-02, -5.731745e-05, -1.842863e-04, 8.880942e-06, 1.865068e-06, -6.438469e-07, 5.024157e-08, 1.119831e-08),
    2: (0.0, 1.483761e-02, -1.804611e-03, 1.057368e-03, 8.661125e-06, -4.482724e-05, 1.939628e-05, -3.994451e-06, -1.078121e-06),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US9323031B2/example-3")
lens.surfaces.add(index=0, thickness=INF)
for i, (radius, thickness, glass) in enumerate(ROWS, start=1):
    extra = {}
    if i in ASPHERES:
        conic, *terms = ASPHERES[i]
        extra = {
            "surface_type": "odd_asphere",
            "conic": conic,
            "coefficients": [0.0, 0.0, *terms],  # starts with r^1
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
# From surface 15, the last one with power, with the plates as thickness / index.
out["bf"] = paraxial_focus(lens) + (
    sum(t / (glass[0] if glass else 1) for _, t, glass in ROWS[14:-1])
)
print(json.dumps(out))
