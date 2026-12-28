"""US11150467B2/embodiment-3: wide-angle lens, 8 elements, 8.05 mm, f/4. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 7
EPD = 8.05 / 4

ROWS = [  # radius, thickness, (index, Abbe number)
    (47.043, 2.2, (1.755, 52.32)),  # 1
    (10.972, 8.05, None),
    (16.238, 1.5, (1.59282, 68.63)),
    (8.975, 8.46, None),
    (-56.618, 6.7, (1.85025, 30.05)),  # 5
    (-25.741, 4.0, None),
    (INF, 4.0, None),  # 7: stop
    (-36.732, 6.16, (1.4971, 81.56)),
    (-10.65, 1.12, None),
    (16.329, 1.4, (1.85025, 30.05)),  # 10
    (14.422, 6.07, (1.437, 95.1)),
    (-13.895, 0.24, None),
    (-12.74, 1.1, (2.0033, 28.27)),
    (-50.712, 0.25, None),
    (-625.576, 2.25, (1.437, 95.1)),  # 15
    (-26.985, 15.44, None),
    (INF, 1.5, (1.51633, 64.14)),
    (INF, 0.5, None),
]

ASPHERES = {  # surface: K, A4, A6, A8
    8: (52.6909, -5.71261e-05, 4.12322e-07, 0.0),
    9: (1.08114, 5.10417e-05, 3.13406e-07, 8.03706e-09),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US11150467B2/embodiment-3")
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
# From surface 16, the last one with power, with the plates as thickness / index.
out["bf"] = paraxial_focus(lens) + (
    sum(t / (glass[0] if glass else 1) for _, t, glass in ROWS[15:-1])
)
print(json.dumps(out))
