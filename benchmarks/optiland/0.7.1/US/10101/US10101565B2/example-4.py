"""US10101565B2/example-4: camera lens, 7 elements, 16.978 mm, f/2.87. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 4
EPD = 16.978 / 2.87

ROWS = [  # radius, thickness, (index, Abbe number)
    (33.667, 0.5, (1.5927, 35.31)),  # 1
    (6.365, 2.28, (1.883, 40.76)),
    (51.962, 1.14, None),
    (INF, 1.4, None),  # 4: stop
    (-10.752, 0.5, (1.69895, 30.13)),  # 5
    (8.04, 3.11, (1.883, 40.76)),
    (-10.931, 1.17, None),
    (-5.94573, 1.55, (1.56867, 58.5)),
    (-8.24153, 4.493, None),
    (258.28672, 1.201, (1.68201, 31.43)),  # 10
    (49.52891, 0.249, None),
    (120.6635, 1.35, (1.883, 40.76)),
    (-100.0, 2.0, None),
    (INF, 1.3, (1.49784, 54.98)),
    (INF, 2.613, None),  # 15
]

ASPHERES = {  # surface: K, A3, A4, ... A20
    8: (-1.0, 2.2861522e-03, -4.9949435e-03, 3.3483386e-03, -7.5015518e-04, -5.1750522e-04, 4.298391e-04, -1.0672695e-04, -2.6097596e-05, 3.1013165e-05, -7.7837347e-06, -1.7599849e-06, 1.2281672e-06, -9.1395399e-08, -6.0784881e-08, 1.2422264e-08, 5.070714e-10, -3.2671505e-10, 2.3730773e-11),
    9: (-1.0, 2.0691587e-03, -3.000813e-03, 1.3122157e-03, -6.5288011e-06, -1.8624413e-04, 5.1647792e-05, 7.2025229e-06, -5.7239776e-06, 6.1758754e-07, 2.439896e-07, -7.3886864e-08, -1.4360895e-09, 2.9375274e-09, -1.9017547e-10, -5.5363331e-11, 5.8994028e-12, 3.958914e-13, -5.2542757e-14),
    10: (-1.0, 4.8771996e-03, -5.4214725e-03, 7.629411e-04, 1.8556499e-04, -6.9206783e-05, 6.8919389e-07, 2.4062138e-06, -1.9065419e-07, -4.5583276e-08, 5.3485862e-09, 5.5459375e-10, -8.1148605e-11, -4.5531991e-12, 7.677907e-13, 2.2470633e-14, -4.1664211e-15, -4.9469722e-17, 9.7697856e-18),
    11: (-1.0, 3.8734129e-03, -3.3186465e-03, 1.5175402e-04, 1.4610124e-04, -2.6560802e-05, -1.4902317e-06, 8.3140486e-07, -2.8759497e-08, -1.2225967e-08, 9.446107e-10, 8.3855914e-11, -9.9278279e-12, -1.6287784e-13, 4.3963915e-14, -6.9690143e-16, -6.2998485e-17, 3.2617438e-18, -8.4650758e-20),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US10101565B2/example-4")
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
# From surface 13, the last one with power, with the plates as thickness / index.
out["bf"] = paraxial_focus(lens) + (
    sum(t / (glass[0] if glass else 1) for _, t, glass in ROWS[12:-1])
)
print(json.dumps(out))
