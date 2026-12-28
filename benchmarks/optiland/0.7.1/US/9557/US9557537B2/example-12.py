"""US9557537B2/example-12: camera lens, 17 elements, 1 mm, f/2.4. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1  # not given in the patent
EPD = 1 / 2.4

ROWS = [  # radius, thickness, (index, Abbe number)
    (-4.9772, 0.4879, (1.491, 57.58)),  # 1: stop
    (-29.238, 0.4596, None),
    (3.9868, 0.209, (1.744, 44.78)),
    (1.9623, 1.2658, None),
    (-5.3152, 0.209, (1.7725, 49.6)),  # 5
    (13.2288, 0.3951, None),
    (16.5895, 0.2788, (1.744, 44.78)),
    (4.1944, 1.3385, None),
    (12.5852, 0.4879, (1.72342, 37.95)),
    (-7.5713, 3.634, None),  # 10
    (8.9101, 0.3535, (1.7552, 27.51)),
    (31.9941, 0.9979, None),
    (5.2105, 0.435, (1.51633, 64.14)),
    (17.8677, 0.9595, None),
    (-5.5116, 0.3485, (1.65844, 50.88)),  # 15
    (4.1858, 0.8371, (1.58913, 61.14)),
    (-5.0642, 0.0904, None),
    (6.5651, 0.1742, (1.80518, 25.42)),
    (2.7107, 0.6723, (1.48749, 70.23)),
    (-6.4176, 0.057, None),  # 20
    (3.406, 0.1758, (1.7552, 27.51)),
    (6.0219, 0.316, None),
    (-3.7602, 0.1743, (1.7725, 49.6)),
    (2.0273, 0.0504, None),
    (2.6802, 0.3832, (1.64769, 33.79)),  # 25
    (20.6899, 0.0104, None),
    (2.0156, 0.5501, (1.51633, 64.14)),
    (-3.6246, 0.0208, None),
    (5.0353, 0.1742, (1.834, 37.16)),
    (1.4263, 0.0105, None),  # 30
    (1.4779, 0.4448, (1.48749, 70.23)),
    (-6.9697, 3.1075, None),
    (INF, 0.2091, (1.50847, 61.19)),
    (INF, -0.00795, None),
]

ASPHERES = {  # surface: K, A3, A4, ... A13
    1: (-0.2, 8.88629e-03, 6.52304e-02, -2.57746e-02, 1.67479e-03, 6.42427e-04, 6.29479e-05, -2.86761e-05, -8.02107e-07, -1.73363e-06, 3.51041e-07, 4.67982e-08),
    2: (-3.79783, 1.38954e-02, 4.53365e-02, -9.25232e-03, -9.4857e-04, -1.43694e-03, 3.24794e-04, 1.8424e-04, 3.40995e-05, -2.13779e-05, -7.69755e-06, 2.27537e-06),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US9557537B2/example-12")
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
# From surface 32, the last one with power, with the plates as thickness / index.
out["bf"] = paraxial_focus(lens) + (
    sum(t / (glass[0] if glass else 1) for _, t, glass in ROWS[31:-1])
)
print(json.dumps(out))
