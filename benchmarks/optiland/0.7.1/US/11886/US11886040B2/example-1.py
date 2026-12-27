"""US11886040B2/example-1: camera lens, 8 elements, 16.4 mm, f/0.97. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 9
EPD = 16.4 / 0.97

ROWS = [  # radius, thickness, (index, Abbe number)
    (76.53351, 2.0, (1.83481, 42.7)),  # 1
    (25.97218, 6.4894, None),
    (582.21683, 3.0, (1.72, 50.2)),
    (41.34847, 26.89825, None),
    (210.53601, 20.0, (1.58313, 59.4)),  # 5
    (-48.5836, 0.5, None),
    (48.98875, 10.0, (1.755, 52.3)),
    (-3167.61343, 5.0, None),
    (INF, 22.63881, None),  # 9: stop
    (-22.30331, 3.0, (1.95906, 17.5)),  # 10
    (73.88613, 3.0, None),
    (98.52309, 10.0, (1.801, 35)),
    (-30.25892, 0.1, None),
    (43.48329, 8.0, (1.6935, 53.2)),
    (-42.51341, 1.71479, None),  # 15
    (-65.69558, 2.0, (1.95906, 17.5)),
    (-90.68973, 15.0, None),
    (INF, 3.6, (1.5168, 64.2)),
    (INF, 2.50831, None),
]

ASPHERES = {  # surface: K, A3, A4, A5, A6
    14: (0.0, 9.0694535e-06, -8.9190205e-06, 1.3947544e-07, -7.8986724e-09),
    15: (0.0, 1.5152694e-06, 5.0008283e-06, -2.245941e-07, 6.3532621e-09),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US11886040B2/example-1")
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
