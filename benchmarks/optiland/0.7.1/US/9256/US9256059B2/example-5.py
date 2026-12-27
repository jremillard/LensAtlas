"""US9256059B2/example-5: camera lens, 18 elements, 18.36 mm, f/3.6. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 15
EPD = 18.36 / 3.6

ROWS = [  # radius, thickness, (index, Abbe number)
    (57.16, 2.3, (1.72916, 54.67)),  # 1
    (22.528, 6.58, None),
    (49.006, 0.08, (1.514, 53)),
    (34.972, 1.8, (1.72916, 54.67)),
    (20.582, 6.82, None),  # 5
    (140.113, 2.83, (1.8042, 46.5)),
    (26.861, 0.08, (1.514, 53)),
    (22.282, 6.38, None),
    (38.568, 5.53, (1.68893, 31.16)),
    (-174.256, 27.19, None),  # 10
    (45.249, 2.0, (1.83512, 41.83)),
    (23.574, 0.01, (1.514, 42.8)),
    (23.574, 3.39, (1.62745, 50.43)),
    (-229.978, 6.13, None),
    (INF, 1.9, None),  # 15: stop
    (20.4, 6.36, (1.55344, 50.79)),
    (-26.81, 0.01, (1.514, 42.8)),
    (-26.81, 2.5, (1.83481, 42.72)),
    (-85.945, 1.0, None),
    (55.65, 2.0, (1.83492, 42.42)),  # 20
    (12.055, 0.01, (1.514, 42.8)),
    (12.055, 6.97, (1.50026, 80.83)),
    (-20.892, 0.01, (1.514, 42.8)),
    (-20.892, 2.0, (1.755, 47.38)),
    (62.339, 1.23, None),  # 25
    (1000.024, 4.18, (1.58313, 59.39)),
    (-23.764, 37.73, None),
    (INF, 1.9, (1.5168, 64.2)),
    (INF, 1.0, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    3: (-1.652, 1.46e-05, 1.409e-08, -7.462e-11, 1.315e-13, -2.952e-17, -9.759e-21),
    8: (-4.451, 3.729e-05, -1.113e-07, 3.954e-11, 1.091e-13, 1.792e-17, -9.759e-21),
    26: (0.0, 2.144e-05, 2.084e-07, 1.101e-09, 1.498e-11, 0.0, 0.0),
    27: (-12.499, -9.038e-05, 1.124e-06, -7.338e-09, 5.385e-11, 0.0, 0.0),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US9256059B2/example-5")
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
