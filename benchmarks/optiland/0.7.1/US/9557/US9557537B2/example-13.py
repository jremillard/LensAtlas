"""US9557537B2/example-13: wide-angle lens, 17 elements, 1 mm, f/2.4. Optiland 0.7.1.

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
    (-6.2945, 0.617, (1.491, 57.58)),  # 1: stop
    (-36.9762, 0.4407, None),
    (5.5617, 0.2645, (1.744, 44.78)),
    (2.6583, 1.6528, None),
    (-8.6232, 0.2643, (1.7725, 49.6)),  # 5
    (4.4749, 1.6249, None),
    (11.0059, 0.3514, (1.72342, 37.95)),
    (4.6046, 0.6376, None),
    (5.4714, 0.5242, (1.51823, 58.9)),
    (23.9645, 1.943, None),  # 10
    (26.2442, 0.6169, (1.59551, 39.24)),
    (-7.4143, 1.3524, None),
    (7.5453, 0.5202, (1.56732, 42.82)),
    (-45.7149, 0.2465, None),
    (-7.1415, 0.2756, (1.62041, 60.29)),  # 15
    (3.0009, 0.9779, (1.56732, 42.82)),
    (-16.4634, 3.2221, None),
    (6.2262, 0.221, (1.80518, 25.42)),
    (3.4352, 0.6273, (1.48749, 70.23)),
    (-6.49, 0.0748, None),  # 20
    (4.5489, 0.408, (1.48749, 70.23)),
    (23.5065, 0.1685, None),
    (-4.4255, 0.2217, (1.7725, 49.6)),
    (2.1217, 0.0459, None),
    (2.5152, 0.615, (1.51633, 64.14)),  # 25
    (19.3927, 0.0177, None),
    (2.4331, 0.6805, (1.48749, 70.23)),
    (-3.4247, 0.0264, None),
    (5.4413, 0.2203, (1.804, 46.57)),
    (1.5579, 0.0133, None),  # 30
    (1.6008, 0.6231, (1.51633, 64.14)),
    (-8.8143, 3.7748, None),
    (INF, 0.2644, (1.50847, 61.19)),
    (INF, -0.006999, None),
]

ASPHERES = {  # surface: K, A3, A4, ... A13
    1: (-0.2, 2.61886e-02, 2.35097e-02, -9.7892e-03, 8.0998e-04, 1.94939e-04, -1.56162e-05, -5.93326e-06, 2.68336e-07, 1.36726e-07, 5.09739e-10, -1.82143e-09),
    2: (-3.79783, 3.0868e-02, 1.26733e-02, -2.53609e-03, -7.90044e-04, -2.85301e-04, 8.42156e-05, 2.33884e-05, 1.29574e-06, -1.53123e-06, -2.80046e-07, 7.2078e-08),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US9557537B2/example-13")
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
