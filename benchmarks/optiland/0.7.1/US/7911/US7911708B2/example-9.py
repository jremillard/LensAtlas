"""US7911708B2/example-9: telephoto lens, 10 elements, 5.2 mm, f/3. Optiland 0.7.1.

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
    (21.7945, 0.8, (1.902, 25.1)),  # 1
    (16.1307, 3.4, (1.6172, 54)),
    (143.7476, 0.72531, None),
    (20.0988, 0.7, (1.85135, 40.1)),
    (4.8159, 3.0, None),  # 5
    (-7.0561, 0.6, (1.755, 52.29)),
    (15.9179, 0.3, None),
    (6.9706, 1.4, (1.82114, 24.06)),
    (69.0406, 7.93142, None),
    (INF, 0.3, None),  # 10: stop
    (4.7796, 1.5, (1.76802, 49.23)),
    (12.8665, 0.1, None),
    (7.8084, 0.8, (1.90366, 31.31)),
    (2.9041, 2.9, (1.59201, 67.05)),
    (-20.5387, 0.3, None),  # 15
    (INF, 0.7, None),
    (13.1655, 0.6, (1.883, 40.77)),
    (7.6286, 3.15712, None),
    (10.9258, 1.1, (1.5168, 64.12)),
    (24.3105, 2.90657, None),  # 20
    (INF, 0.8, (1.5168, 64.12)),
    (INF, 0.5, None),
    (INF, 0.5, (1.5168, 64.12)),
    (INF, 0.406198, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10
    4: (11.0079, 2.1471e-04, -2.4216e-06, 0.0, 0.0),
    9: (-100.0, 1.0333e-03, 6.0249e-05, -6.6054e-06, 3.2616e-07),
    11: (-0.4939, 1.79e-04, 1.9855e-05, 0.0, 0.0),
    15: (-100.0, 3.24e-04, 1.5467e-04, 0.0, 0.0),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US7911708B2/example-9")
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
