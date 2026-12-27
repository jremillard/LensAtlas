"""US7911708B2/example-10: telephoto lens, 10 elements, 5.2 mm, f/3. Optiland 0.7.1.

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
    (22.5789, 0.8, (1.92286, 20.88)),  # 1
    (17.2074, 3.4, (1.754999, 52.32)),
    (76.8562, 0.59589, None),
    (21.0921, 0.7, (1.85135, 40.1)),
    (4.8, 3.0, None),  # 5
    (-7.5984, 0.6, (1.755, 52.29)),
    (16.2867, 0.3, None),
    (6.106, 1.4, (1.82114, 24.06)),
    (24.9329, 8.5553, None),
    (INF, 0.3, None),  # 10: stop
    (5.3286, 1.5, (1.76802, 49.23)),
    (13.9187, 0.1, None),
    (6.5274, 0.8, (1.90366, 31.31)),
    (2.8407, 2.9, (1.59201, 67.05)),
    (-19.07, 0.3, None),  # 15
    (INF, 0.7, None),
    (17.8368, 0.6, (1.883, 40.77)),
    (7.3901, 2.23474, None),
    (23.7123, 1.1, (1.5168, 64.12)),
    (-45.6751, 3.70791, None),  # 20
    (INF, 0.8, (1.5168, 64.12)),
    (INF, 0.5, None),
    (INF, 0.5, (1.5168, 64.12)),
    (INF, 0.406302, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10
    4: (11.3059, 2.7867e-04, -3.5879e-06, 0.0, 0.0),
    9: (-100.0, 2.0619e-03, 3.6937e-05, -6.4402e-06, 3.2643e-07),
    11: (-1.1345, 6.8349e-04, 1.9582e-05, 0.0, 0.0),
    15: (-100.0, -1.4616e-04, 9.3839e-05, 0.0, 0.0),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US7911708B2/example-10")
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
