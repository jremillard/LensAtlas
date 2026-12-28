"""US9557537B2/example-14: wide-angle lens, 17 elements, 1 mm, f/2.2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1  # not given in the patent
EPD = 1 / 2.2

ROWS = [  # radius, thickness, (index, Abbe number)
    (-6.2886, 0.6164, (1.491, 57.58)),  # 1: stop
    (-36.9416, 0.6054, None),
    (5.521, 0.2641, (1.744, 44.78)),
    (2.6427, 1.6337, None),
    (-8.7302, 0.2641, (1.7725, 49.6)),  # 5
    (4.4679, 1.691, None),
    (10.4539, 0.2641, (1.72342, 37.95)),
    (4.6142, 0.6442, None),
    (5.4558, 0.5151, (1.51633, 64.14)),
    (20.4714, 2.1462, None),  # 10
    (25.4956, 0.6872, (1.59551, 39.24)),
    (-6.9765, 0.6377, None),
    (7.726, 0.5671, (1.54814, 45.79)),
    (-38.3319, 0.2463, None),
    (-7.2919, 0.3166, (1.62041, 60.29)),  # 15
    (3.0217, 0.9396, (1.56732, 42.82)),
    (-21.441, 3.4956, None),
    (6.383, 0.2643, (1.80518, 25.42)),
    (3.5042, 0.6302, (1.48749, 70.23)),
    (-6.5022, 0.0748, None),  # 20
    (4.6369, 0.4052, (1.48749, 70.23)),
    (36.9369, 0.1557, None),
    (-4.4572, 0.2468, (1.7725, 49.6)),
    (2.1165, 0.0475, None),
    (2.5243, 0.6215, (1.51633, 64.14)),  # 25
    (18.9649, 0.0176, None),
    (2.4201, 0.6762, (1.48749, 70.23)),
    (-3.4292, 0.0263, None),
    (5.5711, 0.2201, (1.804, 46.57)),
    (1.5612, 0.014, None),  # 30
    (1.6068, 0.6237, (1.51633, 64.14)),
    (-8.8139, 3.7708, None),
    (INF, 0.2642, (1.50847, 61.19)),
    (INF, -0.006849, None),
]

ASPHERES = {  # surface: K, A3, A4, ... A13
    1: (-0.2, 2.50232e-02, 2.37275e-02, -9.80605e-03, 8.15971e-04, 1.92159e-04, -1.53367e-05, -6.03411e-06, 2.5023e-07, 1.2868e-07, 1.16241e-08, -3.57199e-09),
    2: (-3.79783, 2.98568e-02, 1.28594e-02, -2.43828e-03, -7.75812e-04, -2.83525e-04, 8.28747e-05, 2.29879e-05, 1.20211e-06, -1.63349e-06, -1.94059e-07, 5.94465e-08),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US9557537B2/example-14")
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
