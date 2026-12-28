"""US10983308B2/example-9: wide-angle lens, 5 elements, 0.98 mm, f/2.03. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 7
EPD = 0.98 / 2.03

ROWS = [  # radius, thickness, (index, Abbe number)
    (10.8744, 0.9, (1.8042, 46.5)),  # 1
    (3.1241, 2.345, None),
    (47.3453, 0.8, (1.80139, 45.5)),
    (1.6767, 1.435, None),
    (10.6196, 2.0, (1.80809, 22.8)),  # 5
    (-3.9204, -0.075, None),
    (INF, 1.0, None),  # 7: stop
    (2.8701, 0.95, (1.82115, 24.1)),
    (0.8661, 2.2, (1.61881, 63.9)),
    (-2.1039, 1.6553, None),  # 10
    (INF, 0.7, (1.5168, 64.1)),
    (INF, 0.1, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    3: (0.0, 1.32906e-03, -2.45416e-04, -4.29022e-06, 0.0, 0.0),
    4: (-0.522888, 3.8515e-04, 6.91005e-03, -1.27818e-03, 0.0, 0.0),
    8: (-0.912636, -9.63603e-03, -3.4671e-03, 2.84322e-03, -7.5278e-04, 0.0),
    9: (-1.10765, 5.5388e-02, -5.19066e-02, 1.98904e-02, -1.15014e-03, -1.09944e-03),
    10: (-0.934603, 9.91918e-04, 8.34182e-03, -4.55425e-03, 1.14295e-03, 0.0),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US10983308B2/example-9")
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
# From surface 10, the last one with power, with the plates as thickness / index.
out["bf"] = paraxial_focus(lens) + sum(t / (glass[0] if glass else 1) for _, t, glass in ROWS[9:-1])
print(json.dumps(out))
