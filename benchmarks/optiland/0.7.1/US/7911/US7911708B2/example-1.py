"""US7911708B2/example-1: telephoto lens, 10 elements, 5.2 mm, f/3. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 10
EPD = 5.2 / 3

ROWS = [  # radius, thickness, (index, Abbe number)
    (21.3725, 0.8, (1.90366, 31.31)),  # 1
    (15.773, 3.4, (1.603, 65.47)),
    (159.6044, 0.78498, None),
    (20.6225, 0.7, (1.85135, 40.1)),
    (4.8, 3.0, None),  # 5
    (-6.8565, 0.6, (1.755, 52.29)),
    (17.0023, 0.3, None),
    (7.349, 1.4, (1.82114, 24.06)),
    (154.8042, 7.9593, None),
    (INF, 0.3, None),  # 10: stop
    (4.6153, 1.5, (1.76802, 49.23)),
    (11.0713, 0.1, None),
    (7.2985, 0.8, (1.90366, 31.31)),
    (2.8, 2.9, (1.59201, 67.05)),
    (-20.7158, 0.3, None),  # 15
    (INF, 0.7, None),
    (17.5815, 0.6, (1.883, 40.77)),
    (8.7426, 3.07965, None),
    (11.0019, 1.1, (1.5168, 64.12)),
    (24.7103, 2.91543, None),  # 20
    (INF, 0.8, (1.5168, 64.12)),
    (INF, 0.5, None),
    (INF, 0.5, (1.5168, 64.12)),
    (INF, 0.406039, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10
    4: (11.8959, 2.1841e-04, -2.6974e-06, 0.0, 0.0),
    9: (-100.0, 9.2051e-04, 4.7734e-05, -4.8305e-06, 2.3506e-07),
    11: (-0.4635, 1.747e-04, 2.2992e-05, 0.0, 0.0),
    15: (-100.0, 5.556e-04, 1.6461e-04, 0.0, 0.0),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US7911708B2/example-1")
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
