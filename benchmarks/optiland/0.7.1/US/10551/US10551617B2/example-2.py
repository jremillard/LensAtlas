"""US10551617B2/example-2: miniature camera lens, 3 elements, 3.26 mm, f/1.81. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
IMAGE_RADIUS = -4.664
STOP = 1
EPD = 3.26 / 1.81

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, 0.0, None),  # 1: stop
    (2.374, 1.84, (1.497, 81.54)),
    (6.85, 0.3, (1.63387, 23.38)),
    (1.549, 2.45, (1.7432, 49.29)),
    (-7.047, 1.03, None),  # 5
]

ASPHERES = {  # surface: K, A4, A6, A8
    2: (-1.134, 8.6777e-03, -9.9246e-04, 1.15814e-03),
    3: (2.721, 1.08845e-02, -2.12218e-02, 0.0),
    4: (-1.754, -4.11515e-02, 2.70527e-02, -7.55573e-03),
    5: (-43.536, -4.97411e-04, 3.08807e-03, -4.63179e-05),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US10551617B2/example-2")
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
lens.surfaces.add(index=len(ROWS) + 1, radius=IMAGE_RADIUS)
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
