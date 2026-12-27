"""US12366726B2/example-2: wide-angle lens, 18 elements, 14.3 mm, f/1.44. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 21
EPD = 14.3 / 1.44

ROWS = [  # radius, thickness, (index, Abbe number)
    (41.167, 2.0, (1.7725, 49.6)),  # 1
    (18.277, 6.48, None),
    (20.216, 2.0, (1.497, 81.5)),
    (11.196, 12.72, None),
    (-36.549, 1.4, (1.497, 81.5)),  # 5
    (96.566, 4.36, (1.85478, 24.8)),
    (-51.541, 2.45, None),
    (-24.329, 1.2, (1.94594, 18)),
    (-89.671, 2.38, None),
    (228.445, 4.67, (1.90043, 37.4)),  # 10
    (-40.827, 1.0, None),
    (290.73, 1.0, (1.84666, 23.8)),
    (37.037, 5.59, (1.70154, 41.2)),
    (-89.055, 1.0, None),
    (50.578, 3.46, (1.94594, 18)),  # 15
    (-1297.226, 0.15, None),
    (48.954, 0.99, (1.64769, 33.8)),
    (26.161, 6.06, None),
    (-29.945, 1.0, (1.61293, 37)),
    (-43.997, 1.0, None),  # 20
    (INF, 6.0, None),  # 21: stop
    (-228.377, 0.8, (1.6398, 34.5)),
    (70.06, 0.15, None),
    (29.85, 9.75, (1.497, 81.5)),
    (-23.499, 0.9, (1.76182, 26.5)),  # 25
    (-53.73, 0.15, None),
    (27.052, 8.04, (1.497, 81.5)),
    (-77.884, 6.86, None),
    (-9993.255, 2.5, (1.854, 40.4)),
    (57.332, 1.0, None),  # 30
    (36.236, 5.98, (1.497, 81.5)),
    (-224.962, 1.2, (1.85478, 24.8)),
    (-839.098, 13.26, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (0.0, -3.25963e-05, 3.69158e-08, -1.11928e-10, 7.18986e-14),
    4: (-1.51002, 4.08082e-05, -6.863e-08, 5.70637e-11, 0.0),
    29: (0.0, -1.96185e-05, -7.39653e-08, 2.56837e-10, -5.67631e-13),
    30: (0.0, 1.28253e-05, -3.74763e-08, 3.47109e-10, -7.18916e-13),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US12366726B2/example-2")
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
