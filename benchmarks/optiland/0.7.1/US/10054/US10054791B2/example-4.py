"""US10054791B2/example-4: wide-angle lens, 6 elements, 3.379 mm, f/2.29. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 5
EPD = 3.379 / 2.29

ROWS = [  # radius, thickness, (index, Abbe number)
    (46.3782, 1.0201, (1.77198, 49.64)),  # 1
    (3.4707, 2.4399, None),
    (-891.9862, 1.8921, (1.8061, 40.93)),
    (-10.1687, 2.262, None),
    (INF, 0.2501, None),  # 5: stop
    (11.989, 0.8, (1.85, 22.84)),
    (7.7518, 2.0614, None),
    (16.61, 2.063, (1.8061, 40.93)),
    (-9.3348, 0.1549, None),
    (7.706, 3.1235, (1.70788, 54.61)),  # 10
    (-5.8063, 0.27, None),
    (-4.8699, 0.8, (1.95906, 17.47)),
    (-39.2316, 4.2683, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    3: (4.000009, -2.0050681e-04, -1.1390021e-04, 3.7236185e-05, -2.8017799e-06, 6.8811735e-09, 7.1620841e-09),
    4: (-0.14980164, -1.8499323e-04, 2.7187491e-05, 7.8688595e-06, -8.1502255e-07, -3.6155519e-08, 4.6971967e-09),
    8: (-3.7418395, 3.0297894e-04, -1.0507689e-04, 2.7014417e-07, 3.9331389e-07, -4.358542e-07, -5.5369866e-09),
    9: (-1.17492582, -8.7593446e-05, -6.1083751e-05, 6.3442454e-07, -8.2423003e-07, -8.3853579e-09, -2.0161176e-09),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US10054791B2/example-4")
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
out["bf"] = paraxial_focus(lens)
print(json.dumps(out))
