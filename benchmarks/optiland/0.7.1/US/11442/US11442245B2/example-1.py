"""US11442245B2/example-1: camera lens, 9 elements, 48.57 mm, f/3.56. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 4
EPD = 48.57 / 3.56

ROWS = [  # radius, thickness, (index, Abbe number)
    (80.042, 1.03, (1.64769, 33.84)),  # 1
    (16.036, 3.44, (1.8707, 40.73)),
    (90.657, 3.21, None),
    (INF, 6.76, None),  # 4: stop
    (-29.212, 1.01, (1.61293, 37.01)),  # 5
    (21.196, 3.89, (1.883, 39.22)),
    (-30.375, 1.0, None),
    (-16.556, 1.05, (1.54814, 45.83)),
    (45.149, 5.26, (1.6516, 58.55)),
    (-18.741, 1.19, None),  # 10
    (-22.131, 1.5, (1.7725, 49.5)),
    (-25.008, 5.46, None),
    (-24.341, 3.63, (1.84667, 23.79)),
    (-117.508, 4.62, None),
    (INF, 4.86, (2.001, 29.13)),  # 15
    (-62.542, 18.83, None),
    (INF, 2.85, (1.5168, 64.2)),
    (INF, 1.303282, None),
]

ASPHERES = {  # surface: K, A4, A5, ... A20
    11: (0.0, 6.9329378e-05, -1.1194555e-05, 1.0209655e-06, 4.710019e-08, -4.7484147e-09, -3.7046349e-10, -1.6184739e-11, 2.1199506e-12, 1.9561961e-13, 5.5631129e-15, -2.0998957e-16, 1.0517148e-16, -1.6198261e-17, -3.1633953e-18, 3.6331743e-19, -8.3331366e-21, 2.3412194e-23),
    12: (0.0, 9.3215004e-05, -1.5152273e-05, 1.6898484e-06, 1.1019899e-08, -5.9591306e-09, -3.712065e-10, 8.5503067e-12, 2.0154094e-12, 2.1470193e-13, 5.7714951e-15, -8.49189e-16, -1.6311106e-16, -5.2589862e-18, -2.6370718e-20, -1.6585141e-20, 2.6087053e-20, -1.4985752e-21),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US11442245B2/example-1")
lens.surfaces.add(index=0, thickness=INF)
for i, (radius, thickness, glass) in enumerate(ROWS, start=1):
    extra = {}
    if i in ASPHERES:
        conic, *terms = ASPHERES[i]
        extra = {
            "surface_type": "odd_asphere",
            "conic": conic,
            "coefficients": [0.0, 0.0, 0.0, *terms],  # starts with r^1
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
# From surface 16, the last one with power, with the plates as thickness / index.
out["bf"] = paraxial_focus(lens) + (
    sum(t / (glass[0] if glass else 1) for _, t, glass in ROWS[15:-1])
)
print(json.dumps(out))
