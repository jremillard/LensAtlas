"""US9557537B2/example-1: wide-angle lens, 17 elements, 1 mm, f/2.4. Optiland 0.7.1.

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
    (-6.2339, 0.6111, (1.491, 57.58)),  # 1: stop
    (-36.62, 0.2121, None),
    (6.463, 0.2618, (1.713, 53.87)),
    (2.1936, 1.9428, None),
    (-4.5949, 0.3492, (1.7725, 49.6)),  # 5
    (-82.0382, 2.1973, None),
    (22.6692, 0.3491, (1.801, 34.97)),
    (6.7254, 0.662, None),
    (189.8556, 0.5931, (1.51633, 64.14)),
    (-7.3481, 1.833, None),  # 10
    (25.0172, 0.6111, (1.71736, 29.52)),
    (-17.4883, 0.1587, None),
    (7.947, 0.5454, (1.51742, 52.43)),
    (-45.2934, 0.3153, None),
    (-18.3154, 0.2182, (1.618, 63.33)),  # 15
    (3.5197, 0.4066, None),
    (3.8078, 0.8087, (1.51742, 52.43)),
    (-11.5501, 3.9209, None),
    (25.6792, 0.2182, (1.801, 34.97)),
    (4.4693, 0.4889, (1.48749, 70.23)),  # 20
    (-4.9179, 0.0711, None),
    (12.236, 0.2209, (1.51633, 64.14)),
    (-5.7097, 0.235, None),
    (-3.0566, 0.5477, (1.7725, 49.6)),
    (2.1103, 0.0261, None),  # 25
    (2.2745, 0.4421, (1.48749, 70.23)),
    (-10.5175, 0.0261, None),
    (2.368, 0.6755, (1.51633, 64.14)),
    (-3.6725, 0.0261, None),
    (14.5344, 0.2181, (1.804, 46.57)),  # 30
    (1.6427, 0.0261, None),
    (1.7388, 0.4307, (1.58913, 61.14)),
    (-8.7293, 3.8807, None),
    (INF, 0.2619, (1.50847, 61.19)),
    (INF, -0.008263, None),  # 35
]

ASPHERES = {  # surface: K, A3, A4, ... A12
    1: (-0.2, 2.35617e-02, 2.62012e-02, -9.44838e-03, 6.15118e-04, 2.21754e-04, -1.35923e-05, -4.90001e-06, -3.56069e-08, 5.47945e-08, 3.60075e-09),
    2: (-3.79783, 2.79988e-02, 1.33531e-02, -1.82872e-03, -8.20912e-04, -1.14104e-04, 1.08794e-05, 9.48372e-06, 1.43417e-06, 2.43244e-07, -1.5169e-07),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US9557537B2/example-1")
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
# From surface 33, the last one with power, with the plates as thickness / index.
out["bf"] = paraxial_focus(lens) + (
    sum(t / (glass[0] if glass else 1) for _, t, glass in ROWS[32:-1])
)
print(json.dumps(out))
