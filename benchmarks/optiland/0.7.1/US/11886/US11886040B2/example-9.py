"""US11886040B2/example-9: camera lens, 8 elements, 16.4 mm, f/0.95. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 9
EPD = 16.4 / 0.95

ROWS = [  # radius, thickness, (index, Abbe number)
    (65.48575, 2.0, (1.83481, 42.7)),  # 1
    (26.01465, 6.27125, None),
    (180.27847, 3.0, (1.72, 50.2)),
    (33.15156, 29.99659, None),
    (518.38382, 20.0, (1.58313, 59.4)),  # 5
    (-45.30251, 0.5, None),
    (47.57602, 10.0, (1.755, 52.3)),
    (21014.60321, 7.0, None),
    (INF, 20.44833, None),  # 9: stop
    (-23.25585, 3.0, (2.1042, 17)),  # 10
    (89.54463, 3.0, None),
    (119.38402, 10.0, (1.801, 35)),
    (-30.23344, 0.1, None),
    (48.37039, 8.0, (1.6935, 53.2)),
    (-41.27182, 1.71479, None),  # 15
    (-70.59538, 2.0, (2.1042, 17)),
    (-78.06544, 15.0, None),
    (INF, 3.6, (1.5168, 64.2)),
    (INF, 4.02156, None),
]

ASPHERES = {  # surface: K, A3, A4, A5, A6
    14: (0.0, 5.8835577e-06, -9.9393326e-06, 1.5002933e-07, -8.4464704e-09),
    15: (0.0, -9.6259301e-06, 5.0144763e-06, -2.6483741e-07, 5.3929464e-09),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US11886040B2/example-9")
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
