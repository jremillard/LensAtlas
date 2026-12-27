"""US9323031B2/example-4: wide-angle lens, 7 elements, 2.14 mm, f/2.3. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 11
EPD = 2.14 / 2.3

ROWS = [  # radius, thickness, (index, Abbe number)
    (15.4144, 1.0, (1.7433, 49.33)),  # 1
    (3.1692, 1.42, None),
    (15.0866, 0.8, (1.7725, 49.6)),
    (2.7907, 1.98, None),
    (12.3356, 1.72, (1.95906, 17.47)),  # 5
    (-12.3356, 0.1, None),
    (4.5066, 0.8, (1.95906, 17.47)),
    (2.341, 0.24, None),
    (2.9972, 3.34, (1.48749, 70.23)),
    (-2.9972, 0.1, None),  # 10
    (INF, 1.5, None),  # 11: stop
    (5.0625, 2.11, (1.48749, 70.23)),
    (-5.0625, 0.18, None),
    (-3.155, 1.1, (1.95906, 17.47)),
    (-5.6031, 0.5, None),  # 15
    (INF, 1.0, (1.51633, 64.14)),
    (INF, 1.43, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (0.0, 1.313101e-03, -2.11715e-05, -1.352443e-06, 5.112565e-08),
    2: (0.0, 7.399371e-04, 7.609162e-06, 3.678594e-05, -8.002525e-06),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US9323031B2/example-4")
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
# From surface 15, the last one with power, with the plates as thickness / index.
out["bf"] = paraxial_focus(lens) + (
    sum(t / (glass[0] if glass else 1) for _, t, glass in ROWS[14:-1])
)
print(json.dumps(out))
