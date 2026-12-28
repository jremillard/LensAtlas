"""US9557537B2/example-4: wide-angle lens, 17 elements, 1 mm, f/2.4. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1  # not given in the patent
EPD = 1 / 2.4

ROWS = [  # radius, thickness, (index, Abbe number)
    (-6.2196, 0.6097, (1.491, 57.58)),  # 1: stop
    (-36.5359, 0.087, None),
    (5.0472, 0.2613, (1.63854, 55.38)),
    (2.5658, 1.8304, None),
    (-11.5417, 0.2612, (1.7725, 49.6)),  # 5
    (4.5938, 2.2287, None),
    (17.2394, 0.2613, (1.72342, 37.95)),
    (5.8448, 1.1719, None),
    (-29.7665, 0.3752, (1.51633, 64.14)),
    (-10.5419, 1.527, None),  # 10
    (13.6744, 0.513, (1.69895, 30.13)),
    (-16.1425, 0.0261, None),
    (9.7734, 0.3555, (1.51633, 64.14)),
    (50.1441, 0.4897, None),
    (-15.9757, 0.2177, (1.618, 63.33)),  # 15
    (4.9567, 0.837, (1.51742, 52.43)),
    (-10.5684, 4.5357, None),
    (8.9798, 0.2177, (1.80518, 25.42)),
    (4.9739, 0.4731, (1.48749, 70.23)),
    (-7.236, 0.073, None),  # 20
    (3.263, 0.2178, (1.48749, 70.23)),
    (8.1186, 0.3634, None),
    (-4.2634, 0.2176, (1.7725, 49.6)),
    (2.004, 0.0261, None),
    (2.1068, 0.6689, (1.48749, 70.23)),  # 25
    (-34.37, 0.026, None),
    (2.7143, 0.7181, (1.51633, 64.14)),
    (-3.632, 0.026, None),
    (5.6565, 0.2177, (1.804, 46.57)),
    (1.621, 0.0262, None),  # 30
    (1.6931, 0.3727, (1.48749, 70.23)),
    (-8.7092, 3.8559, None),
    (INF, 0.2613, (1.50847, 61.19)),
    (INF, -0.008264, None),
]

ASPHERES = {  # surface: K, A3, A4, ... A13
    1: (-0.2, 2.7939e-02, 1.92791e-02, -7.87799e-03, 4.64334e-04, 2.28302e-04, -1.8907e-05, -5.29021e-06, 1.54267e-07, 1.04885e-07, 4.92499e-09, -1.00277e-09),
    2: (-3.79783, 3.03502e-02, 1.18665e-02, -3.26065e-03, -6.86222e-04, 1.57048e-05, 3.72723e-05, 5.52133e-06, -3.21457e-07, -4.53422e-08, -1.34212e-07, 1.90486e-08),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US9557537B2/example-4")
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
# From surface 32, the last one with power, with the plates as thickness / index.
out["bf"] = paraxial_focus(lens) + (
    sum(t / (glass[0] if glass else 1) for _, t, glass in ROWS[31:-1])
)
print(json.dumps(out))
