"""US11886040B2/example-3: camera lens, 8 elements, 16.4 mm, f/1.12. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 9
EPD = 16.4 / 1.12

ROWS = [  # radius, thickness, (index, Abbe number)
    (81.52939, 2.0, (1.73779, 54.22)),  # 1
    (27.26458, 16.13348, None),
    (105.84028, 3.0, (1.63163, 34.88)),
    (33.26965, 27.2101, None),
    (-428.92544, 20.0, (1.58313, 59.37)),  # 5
    (-48.03573, 0.5, None),
    (44.10977, 10.0, (1.755, 52.32)),
    (-318.91376, -0.30786, None),
    (INF, 24.97128, None),  # 9: stop
    (-21.89029, 3.0, (1.95906, 17.47)),  # 10
    (63.31814, 3.0, None),
    (107.30665, 10.0, (1.801, 34.97)),
    (-28.19416, 0.1, None),
    (47.12377, 8.0, (1.8061, 40.93)),
    (-45.81782, 1.71479, None),  # 15
    (-80.05048, 2.0, (1.95906, 17.47)),
    (-453.12967, 14.0, None),
    (INF, 3.61667, (1.5168, 64.2)),
    (INF, 1.80313, None),
]

ASPHERES = {  # surface: K, A3, A4, A5, A6
    14: (0.0, 2.1745943e-05, -7.3733307e-06, 4.8455074e-08, -9.431111e-09),
    15: (0.0, 3.052088e-05, 1.6987087e-06, -2.5205726e-07, 6.4695736e-09),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US11886040B2/example-3")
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
