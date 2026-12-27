"""US10101565B2/example-1: camera lens, 7 elements, 19.129 mm, f/2.88. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 4
EPD = 19.129 / 2.88

ROWS = [  # radius, thickness, (index, Abbe number)
    (33.667, 0.5, (1.5927, 35.31)),  # 1
    (6.365, 2.28, (1.883, 40.76)),
    (51.962, 1.14, None),
    (INF, 1.4, None),  # 4: stop
    (-10.752, 0.5, (1.69895, 30.13)),  # 5
    (8.04, 3.11, (1.883, 40.76)),
    (-10.931, 1.17, None),
    (-6.79295, 1.55, (1.56867, 58.5)),
    (-10.81559, 4.493, None),
    (-39.36209, 1.55, (1.68201, 31.43)),  # 10
    (58.13827, 0.3, None),
    (124.77, 4.32, (1.883, 40.76)),
    (-31.869, 2.0, None),
    (INF, 1.3, (1.49784, 54.98)),
    (INF, 2.225, None),  # 15
]

ASPHERES = {  # surface: K, A3, A4, ... A20
    8: (-1.0, 1.3782299e-03, -3.9906529e-03, 3.0279366e-03, -7.2335607e-04, -5.2662171e-04, 4.317405e-04, -1.0667147e-04, -2.6123249e-05, 3.1013165e-05, -7.7837347e-06, -1.7599849e-06, 1.2281672e-06, -9.1395399e-08, -6.0784881e-08, 1.2422264e-08, 5.070714e-10, -3.2671505e-10, 2.3730773e-11),
    9: (-1.0, 1.6676754e-03, -2.4750326e-03, 1.2407224e-03, -2.834425e-05, -1.8838124e-04, 5.2306441e-05, 7.3270033e-06, -5.742649e-06, 6.1758754e-07, 2.439896e-07, -7.3886864e-08, -1.4360895e-09, 2.9375274e-09, -1.9017547e-10, -5.5363331e-11, 5.8994028e-12, 3.958914e-13, -5.2542757e-14),
    10: (-1.0, 7.1558711e-03, -4.5021273e-03, 5.5943157e-04, 1.8141289e-04, -6.8061703e-05, 7.9699513e-07, 2.4057863e-06, -1.9151359e-07, -4.5583276e-08, 5.3485862e-09, 5.5459375e-10, -8.1148605e-11, -4.5531991e-12, 7.677907e-13, 2.2470633e-14, -4.1664211e-15, -4.9469722e-17, 9.7697856e-18),
    11: (-1.0, 5.5995896e-03, -2.8612644e-03, 1.4221896e-04, 1.3246894e-04, -2.6896787e-05, -1.3966448e-06, 8.5583589e-07, -3.0874398e-08, -1.2225967e-08, 9.446107e-10, 8.3855914e-11, -9.9278279e-12, -1.6287784e-13, 4.3963915e-14, -6.9690143e-16, -6.2998485e-17, 3.2617438e-18, -8.4650758e-20),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US10101565B2/example-1")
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
