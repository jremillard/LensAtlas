"""US9709778B2/example-2: wide-angle lens, 9 elements, 5.57 mm, f/2.2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 8
EPD = 5.57 / 2.2

ROWS = [  # radius, thickness, (index, Abbe number)
    (8.0976, 2.1002, (1.84661, 23.78)),  # 1
    (3.4845, 1.5206, None),
    (17.3747, 1.7787, (1.71736, 29.52)),
    (4.5631, 1.2618, None),
    (12.1618, 2.4443, (1.92287, 18.9)),  # 5
    (-6.2455, 1.7408, (1.71736, 29.52)),
    (10.2513, 0.3, None),
    (INF, 0.4, None),  # 8: stop
    (9.8535, 2.5307, (1.51633, 64.06)),
    (-4.6098, 0.1, None),  # 10
    (-12.172, 3.3285, (1.603, 65.44)),
    (-4.0854, 1.5824, (1.7847, 26.29)),
    (-12.9717, 0.1, None),
    (21.554, 3.2754, (1.603, 65.44)),
    (-5.2287, 1.6779, (1.83481, 42.73)),  # 15
    (-9.827, 0.6025, None),
    (INF, 0.964, (1.51633, 64.14)),
    (INF, 8.3715, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10
    9: (1.3794506, 2.6747136e-04, -1.6078283e-06, -8.5631968e-07, 7.230168e-08),
    10: (-0.34864653, 4.2601726e-04, 1.7783762e-05, -1.1699084e-06, 1.6188235e-07),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US9709778B2/example-2")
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
