"""US11886040B2/example-5: camera lens, 8 elements, 16 mm, f/1.02. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 9
EPD = 16 / 1.02

ROWS = [  # radius, thickness, (index, Abbe number)
    (100.58172, 2.0, (1.83481, 42.7)),  # 1
    (29.20447, 17.3294, None),
    (102.49622, 3.0, (1.72, 50.2)),
    (35.37128, 26.618, None),
    (684.22791, 20.0, (1.58313, 59.4)),  # 5
    (-49.11435, 0.5, None),
    (45.57082, 10.0, (1.755, 52.3)),
    (-411.05153, 0.0, None),
    (INF, 24.7768, None),  # 9: stop
    (-22.94586, 3.0, (1.95906, 17.5)),  # 10
    (71.12187, 3.0, None),
    (105.94925, 10.0, (1.801, 35)),
    (-28.5241, 0.1, None),
    (47.06154, 8.0, (1.6935, 53.2)),
    (-45.15446, 1.71479, None),  # 15
    (-74.36116, 2.0, (1.95906, 17.5)),
    (-148.96284, 15.0, None),
    (INF, 3.6, (1.5168, 64.2)),
    (INF, 0.6065, None),
]

ASPHERES = {  # surface: K, A3, A4, A5, A6
    14: (0.0, 2.5120812e-05, -9.6032632e-06, 7.5164434e-08, -9.4767507e-09),
    15: (0.0, 3.1649914e-05, 2.5152374e-06, -3.315044e-07, 9.980692e-09),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US11886040B2/example-5")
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
# From surface 17, the last one with power, with the plates as thickness / index.
out["bf"] = paraxial_focus(lens) + (
    sum(t / (glass[0] if glass else 1) for _, t, glass in ROWS[16:-1])
)
print(json.dumps(out))
