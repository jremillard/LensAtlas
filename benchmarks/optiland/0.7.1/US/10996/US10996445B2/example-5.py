"""US10996445B2/example-5: camera lens, 12 elements, 35.114 mm, f/2.9. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 14
EPD = 35.114 / 2.9

ROWS = [  # radius, thickness, (index, Abbe number)
    (52.83846, 2.4, (1.95906, 17.47)),  # 1
    (22.99612, 6.08, None),
    (90.08455, 2.4, (1.43875, 94.66)),
    (30.74659, 2.5, None),
    (33.43633, 4.38, (1.58313, 59.42)),  # 5
    (38.88076, 6.8, None),
    (42.60904, 3.75, (2.00272, 19.32)),
    (350.14048, 0.3, None),
    (365.65836, 3.0, (2.00272, 19.32)),
    (431.91144, 4.002, None),  # 10
    (-61.01515, 3.18, (1.59551, 39.23)),
    (35.84461, 5.4, (1.8707, 40.73)),
    (-66.13986, 4.74, None),
    (INF, 9.3, None),  # 14: stop
    (-20.28161, 2.4, (1.71736, 29.51)),  # 15
    (45.25872, 6.01, (1.62041, 60.37)),
    (-27.24681, 0.3, None),
    (58.91185, 8.5, (1.58313, 59.42)),
    (-30.14228, 1.89, None),
    (-85.42229, 3.03, (1.673, 38.15)),  # 20
    (36.32136, 8.91, (1.55032, 75.5)),
    (-569.05279, 36.245, None),
]

ASPHERES = {  # surface: K, A4, A5, ... A20
    5: (0.0, 1.9176771e-05, -6.41269e-07, 6.6426287e-08, 9.7482444e-10, -9.0174929e-11, -7.1980032e-12, 2.1360896e-13, 2.2501599e-14, 1.2429492e-15, 8.8546258e-17, -2.2935403e-18, -5.7278053e-19, 1.7427104e-20, -7.6724557e-22, -4.0595991e-23, 2.1065506e-24, 3.1320082e-25),
    6: (0.0, 9.5061448e-06, 9.714433e-07, -7.7505364e-08, 4.9366139e-09, 2.3163374e-11, -4.2509925e-12, -1.5733689e-13, -3.3866563e-15, 1.2189464e-15, 6.6411963e-17, 1.3330739e-17, -8.3423563e-20, 1.4036937e-21, -1.3224077e-21, -3.0762347e-22, -1.9649765e-23, 2.7677757e-24),
    18: (0.0, 7.4013388e-07, 2.8562456e-08, -4.7473348e-09, 4.2470415e-09, -9.6280235e-11, -6.619547e-12, 7.3521817e-13, -7.8600011e-15, -5.4154482e-16, -8.9095134e-18, -5.3388062e-18, 2.8984542e-19, 4.7102141e-20, -7.2423023e-22, -6.4423422e-23, -8.1478897e-25, 5.7657128e-26),
    19: (0.0, 1.8422059e-05, -1.5142404e-06, 2.0738192e-07, -9.3115008e-09, -3.1743091e-10, 6.1816706e-11, -1.2066984e-12, -7.2783819e-14, 4.2167316e-15, -3.2075539e-17, 2.4954179e-18, -1.5717942e-19, -1.1918632e-20, -5.5991643e-22, 3.5942709e-23, -2.2072303e-24, 5.1858805e-25),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US10996445B2/example-5")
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
out["bf"] = paraxial_focus(lens)
print(json.dumps(out))
