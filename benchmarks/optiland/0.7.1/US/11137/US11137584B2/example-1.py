"""US11137584B2/example-1: camera lens, 10 elements, 16.31 mm, f/2.85. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 7
EPD = 16.31 / 2.85

ROWS = [  # radius, thickness, (index, Abbe number)
    (19.985, 0.99, (1.52249, 59.83)),  # 1
    (9.049, 4.82, None),
    (26.709, 1.0, (1.51633, 64.06)),
    (12.66, 7.05, None),
    (20.294, 2.49, (1.7725, 49.6)),  # 5
    (-159.552, 2.49, None),
    (INF, 1.99, None),  # 7: stop
    (-180.166, 1.87, (2.00069, 25.46)),
    (-15.738, 1.0, (1.673, 38.26)),
    (-72.853, 0.89, None),  # 10
    (-17.452, 1.49, (1.58313, 59.38)),
    (-11.035, 0.39, None),
    (-13.674, 1.36, (1.80518, 25.42)),
    (24.921, 5.49, (1.59522, 67.73)),
    (-11.886, 3.07, None),  # 15
    (234.089, 3.0, (1.816, 46.62)),
    (-38.338, 2.82, None),
    (-21.997, 3.42, (1.62588, 35.7)),
    (-100.885, 10.86, None),
    (INF, 2.85, (1.51633, 64.14)),  # 20
    (INF, 1.03, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (0.0, -9.2633281e-05, 1.0592633e-06, -1.9635288e-08, 1.0001805e-10),
    4: (0.0, -1.5412787e-04, 7.7711815e-07, -3.8164057e-08, 2.0686376e-10),
    11: (0.0, -2.039642e-04, -5.6370966e-07, -2.1011674e-08, 1.535879e-09),
    12: (0.0, 1.0356481e-05, -1.015386e-06, 5.1433658e-09, 1.3335325e-09),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US11137584B2/example-1")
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
# From surface 19, the last one with power, with the plates as thickness / index.
out["bf"] = paraxial_focus(lens) + (
    sum(t / (glass[0] if glass else 1) for _, t, glass in ROWS[18:-1])
)
print(json.dumps(out))
