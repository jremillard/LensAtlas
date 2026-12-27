"""US9557537B2/example-11: camera lens, 17 elements, 1 mm, f/2.4. Optiland 0.7.1.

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
    (-4.9795, 0.4881, (1.491, 57.58)),  # 1: stop
    (-29.2515, 0.4808, None),
    (3.76, 0.2092, (1.744, 44.78)),
    (1.9711, 1.262, None),
    (-5.4913, 0.2773, (1.7725, 49.6)),  # 5
    (5.0789, 0.4645, None),
    (6.6073, 0.277, (1.744, 44.78)),
    (4.2087, 1.1869, None),
    (11.3905, 0.4882, (1.72342, 37.95)),
    (-7.7356, 3.6248, None),  # 10
    (9.5979, 0.3474, (1.7552, 27.51)),
    (36.4568, 1.122, None),
    (5.1914, 0.434, (1.51633, 64.14)),
    (17.0654, 0.8683, None),
    (-7.1412, 0.3487, (1.65844, 50.88)),  # 15
    (3.7422, 0.8375, (1.58913, 61.14)),
    (-6.1503, 0.0915, None),
    (6.5879, 0.1743, (1.80518, 25.42)),
    (2.7405, 0.6847, (1.48749, 70.23)),
    (-6.0402, 0.0471, None),  # 20
    (3.4078, 0.1742, (1.7552, 27.51)),
    (6.1265, 0.31, None),
    (-3.5731, 0.1743, (1.7725, 49.6)),
    (2.0411, 0.048, None),
    (2.6656, 0.3818, (1.64769, 33.79)),  # 25
    (14.6048, 0.0104, None),
    (2.0865, 0.5465, (1.51633, 64.14)),
    (-3.4214, 0.0209, None),
    (4.7282, 0.1743, (1.834, 37.16)),
    (1.463, 0.0105, None),  # 30
    (1.5184, 0.4373, (1.48749, 70.23)),
    (-6.9731, 3.1243, None),
    (INF, 0.2092, (1.50847, 61.19)),
    (INF, -0.008459, None),
]

ASPHERES = {  # surface: K, A3, A4, ... A13
    1: (-0.2, 1.07921e-02, 6.11282e-02, -2.44055e-02, 1.66534e-03, 5.80072e-04, 4.78867e-05, -2.43595e-05, -2.47283e-07, -2.18507e-06, 6.93448e-07, -2.27566e-08),
    2: (-3.79783, 1.5201e-02, 4.20044e-02, -9.34597e-03, -5.94563e-04, -1.267e-03, 2.43053e-04, 1.40379e-04, 3.39685e-05, -1.54884e-05, -4.72097e-06, 1.19544e-06),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US9557537B2/example-11")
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
