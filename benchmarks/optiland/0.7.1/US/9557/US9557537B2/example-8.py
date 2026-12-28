"""US9557537B2/example-8: wide-angle lens, 17 elements, 1 mm, f/2.4. Optiland 0.7.1.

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
    (-6.2267, 0.6104, (1.491, 57.58)),  # 1: stop
    (-36.5778, 0.4517, None),
    (5.3582, 0.2615, (1.744, 44.78)),
    (2.7214, 1.5321, None),
    (-17.3513, 0.3488, (1.7725, 49.6)),  # 5
    (3.8361, 1.93, None),
    (13.3756, 0.3489, (1.744, 44.78)),
    (4.7802, 0.8862, None),
    (8.1403, 0.3558, (1.51742, 52.43)),
    (26.9236, 1.7249, None),  # 10
    (16.3891, 0.6305, (1.69895, 30.13)),
    (-11.3164, 1.2532, None),
    (7.2775, 0.9414, (1.51633, 64.14)),
    (-6.6917, 0.2439, None),
    (-6.3449, 0.218, (1.618, 63.33)),  # 15
    (2.9047, 0.821, (1.51742, 52.43)),
    (-6890.5782, 2.5743, None),
    (6.0517, 0.3489, (1.80518, 25.42)),
    (3.4371, 0.6839, (1.48749, 70.23)),
    (-5.5529, 0.0429, None),  # 20
    (4.3158, 0.2179, (1.51633, 64.14)),
    (10.6146, 0.3959, None),
    (-3.502, 0.3053, (1.7725, 49.6)),
    (2.2112, 0.0585, None),
    (2.8183, 0.4326, (1.51633, 64.14)),  # 25
    (-19.6823, 0.0496, None),
    (2.4723, 0.711, (1.48749, 70.23)),
    (-3.0065, 0.0261, None),
    (5.8387, 0.218, (1.7725, 49.6)),
    (1.5274, 0.0131, None),  # 30
    (1.5669, 0.6247, (1.48749, 70.23)),
    (-8.7192, 3.7235, None),
    (INF, 0.2616, (1.50847, 61.19)),
    (INF, -0.008227, None),
]

ASPHERES = {  # surface: K, A3, A4, ... A13
    1: (-0.2, 2.7608e-02, 2.21607e-02, -9.46935e-03, 7.06169e-04, 2.22997e-04, -1.60961e-05, -5.86617e-06, 2.00226e-07, 1.09223e-07, 6.57437e-09, -2.15882e-09),
    2: (-3.79783, 3.07921e-02, 1.382e-02, -3.57656e-03, -6.38538e-04, -2.48566e-04, 9.61162e-05, 2.36668e-05, -1.22441e-07, -1.31341e-06, -4.18613e-07, 9.86612e-08),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US9557537B2/example-8")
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
