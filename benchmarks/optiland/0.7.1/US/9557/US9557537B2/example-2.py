"""US9557537B2/example-2: wide-angle lens, 18 elements, 1 mm, f/2.4. Optiland 0.7.1.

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
    (-6.2285, 0.6105, (1.491, 57.58)),  # 1: stop
    (-36.5884, 0.3341, None),
    (5.8197, 0.2617, (1.63854, 55.38)),
    (2.308, 1.7186, None),
    (-7.2994, 0.2616, (1.7725, 49.6)),  # 5
    (4.692, 2.3652, None),
    (22.5769, 0.2616, (1.62299, 58.16)),
    (7.2057, 0.7494, None),
    (-112.5256, 0.5236, (1.51633, 64.14)),
    (-8.8009, 1.2217, None),  # 10
    (17.9259, 0.6134, (1.62588, 35.7)),
    (-9.6007, 0.0261, None),
    (8.3609, 0.5012, (1.48749, 70.23)),
    (-108.0512, 0.1934, None),
    (58.8898, 0.218, (1.618, 63.33)),  # 15
    (3.1581, 0.4063, None),
    (3.3678, 0.8047, (1.51742, 52.43)),
    (-35.3042, 3.5789, None),
    (9.8168, 0.218, (1.801, 34.97)),
    (3.4143, 0.6138, (1.48749, 70.23)),  # 20
    (-5.0181, 0.186, None),
    (-11.9019, 0.3201, (1.51633, 64.14)),
    (-2.0776, 0.0262, None),
    (-1.9449, 0.218, (1.7725, 49.6)),
    (2.0376, 0.0262, None),  # 25
    (2.2912, 0.455, (1.48749, 70.23)),
    (-8.2452, 0.0263, None),
    (2.4063, 0.6526, (1.48749, 70.23)),
    (-1.9244, 0.0261, None),
    (-1.9502, 0.2186, (1.62299, 58.16)),  # 30
    (-2.6782, 0.0261, None),
    (11.4965, 0.218, (1.801, 34.97)),
    (1.6709, 0.0263, None),
    (1.7723, 0.4215, (1.60342, 38.03)),
    (-8.7356, 3.9044, None),  # 35
    (INF, 0.2617, (1.50847, 61.19)),
    (INF, -0.008594, None),
]

ASPHERES = {  # surface: K, A3, A4, ... A12
    1: (-0.2, 2.46352e-02, 2.36638e-02, -9.2759e-03, 6.51962e-04, 2.36779e-04, -1.90717e-05, -5.89742e-06, -4.66676e-09, 8.20958e-08, 1.66618e-08),
    2: (-3.79783, 2.93307e-02, 1.20415e-02, -2.23278e-03, -7.70996e-04, -5.46235e-05, 1.70744e-05, 9.17279e-06, 6.25753e-07, 2.44572e-07, -1.4112e-07),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US9557537B2/example-2")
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
# From surface 35, the last one with power, with the plates as thickness / index.
out["bf"] = paraxial_focus(lens) + (
    sum(t / (glass[0] if glass else 1) for _, t, glass in ROWS[34:-1])
)
print(json.dumps(out))
