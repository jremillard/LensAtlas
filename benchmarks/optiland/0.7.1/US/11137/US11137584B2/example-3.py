"""US11137584B2/example-3: camera lens, 10 elements, 16.48 mm, f/2.88. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 7
EPD = 16.48 / 2.88

ROWS = [  # radius, thickness, (index, Abbe number)
    (33.356, 1.0, (1.53996, 59.73)),  # 1
    (17.01, 5.0, None),
    (29.98, 1.25, (1.51633, 64.06)),
    (9.975, 5.7, None),
    (17.372, 1.66, (1.72916, 54.68)),  # 5
    (48.583, 4.86, None),
    (INF, 2.39, None),  # 7: stop
    (27.246, 2.56, (2.00069, 25.46)),
    (-14.909, 0.64, (1.72047, 34.71)),
    (33.642, 0.83, None),  # 10
    (-25.261, 1.69, (1.58313, 59.38)),
    (-11.86, 0.2, None),
    (-12.204, 0.85, (1.84666, 23.78)),
    (21.022, 4.72, (1.72916, 54.68)),
    (-14.562, 3.34, None),  # 15
    (174.9, 3.16, (1.83481, 42.74)),
    (-35.411, 4.27, None),
    (-22.728, 1.32, (1.85478, 24.8)),
    (-42.023, 11.1, None),
    (INF, 2.85, (1.51633, 64.14)),  # 20
    (INF, 1.1, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (0.0, 2.0475055e-04, -2.8858581e-06, 2.6924719e-08, -1.1080869e-10),
    4: (0.0, 2.2955992e-04, -2.8272217e-06, 2.6938117e-08, -1.4157104e-10),
    11: (0.0, 1.9239198e-05, 3.6727167e-07, 1.5572212e-07, -1.0598583e-09),
    12: (0.0, 1.4097228e-04, 5.1002854e-07, 1.3065139e-07, -2.3152786e-10),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US11137584B2/example-3")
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
