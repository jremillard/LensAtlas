"""US9329362B2/example-5: camera lens, 12 elements, 23.84 mm, f/1.45. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 12
EPD = 23.84 / 1.45

ROWS = [  # radius, thickness, (index, Abbe number)
    (113.654, 1.5, (1.5168, 64.2)),  # 1
    (21.837, 6.91, None),
    (-113.605, 1.5, (1.5168, 64.2)),
    (41.239, 5.34, None),
    (38.235, 3.71, (1.883, 40.8)),  # 5
    (-250.212, 0.3, None),
    (65.386, 2.0, (1.62041, 60.3)),
    (-1417.002, 0.2, None),
    (27.118, 6.98, (1.883, 40.8)),
    (-82.926, 3.51, (1.8081, 22.8)),  # 10
    (24.188, 3.55, None),
    (INF, 7.44, None),  # 12: stop
    (-10.921, 1.3, (1.8061, 40.7)),
    (-15.47, 0.15, None),
    (162.144, 5.12, (1.883, 40.8)),  # 15
    (-14.134, 1.22, (1.75211, 25.1)),
    (-124.649, 4.14, (1.883, 40.8)),
    (-20.466, 1.0, None),
    (-55.253, 3.31, (1.497, 81.6)),
    (-21.859, 1.21, (1.51742, 52.4)),  # 20
    (800.978, 10.0, None),
    (INF, 2.8, (1.5168, 64.2)),
    (INF, 1.878365, None),
]

ASPHERES = {  # surface: K, A3, A4, ... A20
    13: (-0.8988232, 1.8947884e-04, -1.4957505e-04, 4.096606e-04, -1.8494412e-04, 2.3926597e-05, 8.9679619e-06, -2.719697e-06, -2.5227426e-07, 1.5258946e-07, -9.2045049e-10, -4.8858898e-09, 3.3574702e-10, 7.3872241e-11, -8.4047068e-12, -3.9515642e-13, 7.1326566e-14, -1.0318035e-16, -1.562644e-16),
    14: (-0.9062178, -7.2691235e-05, 7.4831621e-04, -6.4099271e-04, 4.7240349e-04, -1.8581759e-04, 3.0411433e-05, 3.9651513e-06, -2.5927741e-06, 3.3213767e-07, 3.1183329e-08, -1.2441849e-08, 7.7954554e-10, 1.1603892e-10, -1.9345948e-11, 4.6243693e-13, 9.2310024e-14, -7.7291813e-15, 1.8590567e-16),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US9329362B2/example-5")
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
# From surface 21, the last one with power, with the plates as thickness / index.
out["bf"] = paraxial_focus(lens) + (
    sum(t / (glass[0] if glass else 1) for _, t, glass in ROWS[20:-1])
)
print(json.dumps(out))
