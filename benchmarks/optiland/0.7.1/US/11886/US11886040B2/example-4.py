"""US11886040B2/example-4: camera lens, 8 elements, 16.5 mm, f/1.03. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 9
EPD = 16.5 / 1.03

ROWS = [  # radius, thickness, (index, Abbe number)
    (53.5892, 2.0, (1.788, 47.4)),  # 1
    (23.85607, 12.34838, None),
    (1131.71835, 3.0, (1.5168, 64.2)),
    (38.16222, 28.38847, None),
    (173.87968, 20.0, (1.58313, 59.4)),  # 5
    (-53.91883, 0.5, None),
    (54.96266, 13.33122, (1.755, 52.3)),
    (-187.02181, 1.0, None),
    (INF, 20.0, None),  # 9: stop
    (-21.10834, 3.0, (1.95906, 17.5)),  # 10
    (68.21153, 3.0, None),
    (181.55923, 10.0, (1.801, 35)),
    (-28.48193, 0.1, None),
    (51.01095, 8.0, (1.8061, 40.9)),
    (-38.72697, 1.71479, None),  # 15
    (-73.63577, 2.0, (1.95906, 17.5)),
    (-227.70763, 15.0, None),
    (INF, 3.6, (1.5168, 64.2)),
    (INF, 3.05424, None),
]

ASPHERES = {  # surface: K, A3, A4, A5, A6
    14: (0.0, 9.1763838e-06, -5.0974125e-06, -7.545051e-08, 5.0458251e-10),
    15: (0.0, 1.7526573e-05, 2.0947244e-06, -4.1101912e-08, 1.2250383e-09),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US11886040B2/example-4")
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
