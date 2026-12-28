"""US9557537B2/example-10: wide-angle lens, 17 elements, 1 mm, f/2.4. Optiland 0.7.1.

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
    (-6.2414, 0.6118, (1.491, 57.58)),  # 1: stop
    (-36.664, 0.5407, None),
    (5.8111, 0.2621, (1.744, 44.78)),
    (2.6629, 1.5984, None),
    (-10.3993, 0.3497, (1.7725, 49.6)),  # 5
    (4.2055, 2.3433, None),
    (12.395, 0.2621, (1.744, 44.78)),
    (4.8156, 0.2489, None),
    (5.0449, 0.5643, (1.51742, 52.43)),
    (31.9401, 2.2188, None),  # 10
    (23.0376, 0.5991, (1.7552, 27.51)),
    (-10.8084, 0.0262, None),
    (8.4162, 0.7582, (1.51633, 64.14)),
    (-9.7229, 0.2444, None),
    (-7.8137, 0.2184, (1.618, 63.33)),  # 15
    (3.0445, 0.9358, (1.51633, 64.14)),
    (-55.062, 3.5208, None),
    (7.7223, 0.3496, (1.80518, 25.42)),
    (3.9666, 0.6165, (1.51633, 64.14)),
    (-6.3298, 0.0622, None),  # 20
    (3.7615, 0.2184, (1.51633, 64.14)),
    (11.3445, 0.3547, None),
    (-4.0971, 0.306, (1.7725, 49.6)),
    (1.9902, 0.0262, None),
    (2.1758, 0.5928, (1.51633, 64.14)),  # 25
    (6.7273, 0.013, None),
    (2.5006, 0.6554, (1.48749, 70.23)),
    (-3.0298, 0.0262, None),
    (4.468, 0.2184, (1.7859, 44.2)),
    (1.5567, 0.0131, None),  # 30
    (1.5995, 0.6144, (1.51633, 64.14)),
    (-8.7398, 3.731, None),
    (INF, 0.2622, (1.50847, 61.19)),
    (INF, -0.006711, None),
]

ASPHERES = {  # surface: K, A3, A4, ... A13
    1: (-0.2, 2.90389e-02, 2.20476e-02, -9.57729e-03, 7.71011e-04, 2.16446e-04, -1.66417e-05, -5.83316e-06, 1.91692e-07, 1.09708e-07, 6.45575e-09, -2.14238e-09),
    2: (-3.79783, 3.38883e-02, 1.16711e-02, -2.71694e-03, -6.89028e-04, -2.73706e-04, 9.24701e-05, 2.49427e-05, 1.09299e-06, -1.90353e-06, -3.75364e-07, 1.05684e-07),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US9557537B2/example-10")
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
