"""US12061319B2/embodiment-2: miniature camera lens, 8 elements, 6.756 mm, f/1.7. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 6.756 / 1.7
HALF_FIELD = 40.0

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.914, None),  # 1: stop
    (2.437, 1.07, (1.5444, 55.82)),
    (8.315, 0.048, None),
    (6.323, 0.27, (1.67, 19.39)),
    (3.789, 0.312, None),  # 5
    (7.206, 0.398, (1.5444, 55.82)),
    (12.648, 0.392, None),
    (68.085, 0.35, (1.64, 23.53)),
    (54.28, 0.375, None),
    (18.983, 0.361, (1.6153, 25.94)),  # 10
    (14.658, 0.551, None),
    (11.354, 0.45, (1.5661, 37.71)),
    (11.818, 0.254, None),
    (3.731, 0.635, (1.5444, 55.82)),
    (8.75, 0.759, None),  # 15
    (-4.716, 0.44, (1.5444, 55.82)),
    (6.048, 0.3, None),
    (INF, 0.21, (1.517, 64.2)),
    (INF, 0.365, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    2: (-0.12876, 8.7511e-04, 3.4255e-04, 4.4563e-04, -1.0666e-03, 9.6726e-04, -4.9426e-04, 1.4498e-04, -2.3254e-05, 1.5374e-06),
    3: (-40.311, -1.57e-02, 3.1025e-02, -3.0419e-02, 1.9493e-02, -8.4796e-03, 2.455e-03, -4.52e-04, 4.7488e-05, -2.1442e-06),
    4: (-2.8822, -3.1967e-02, 4.3264e-02, -3.9047e-02, 2.64e-02, -1.2411e-02, 3.9576e-03, -8.0232e-04, 9.2204e-05, -4.5225e-06),
    5: (-2.9642, -6.0119e-03, 1.8373e-02, -1.2376e-02, 6.3388e-03, -1.0481e-03, -3.9197e-04, 1.8222e-04, 9.0619e-06, -9.1516e-06),
    6: (14.606, -1.1374e-02, 2.9229e-03, -5.3899e-03, 6.8436e-03, -5.304e-03, 2.7692e-03, -8.5971e-04, 1.5284e-04, -1.1756e-05),
    7: (59.025, -1.0999e-02, 6.8279e-04, 4.1974e-05, -5.7709e-03, 1.0674e-02, -9.2482e-03, 4.4494e-03, -1.1356e-03, 1.2112e-04),
    8: (-80.51, -2.1629e-02, -3.0978e-03, 3.4588e-03, -1.0675e-02, 1.2523e-02, -8.6068e-03, 3.5109e-03, -7.8882e-04, 7.3938e-05),
    9: (45.935, -2.0759e-02, -9.5871e-03, 2.486e-02, -3.9333e-02, 3.4744e-02, -1.8802e-02, 6.1553e-03, -1.1209e-03, 8.7181e-05),
    10: (-90.804, -3.2584e-02, -1.1585e-02, 2.8148e-02, -3.2175e-02, 2.179e-02, -9.5104e-03, 2.586e-03, -3.9768e-04, 2.635e-05),
    11: (-83.746, -3.0513e-02, -4.8213e-03, 8.875e-03, -6.4365e-03, 2.7004e-03, -7.2288e-04, 1.2355e-04, -1.1999e-05, 4.9158e-07),
    12: (-90.269, 7.4915e-03, -1.4769e-02, 5.5908e-03, -1.3204e-03, 3.8898e-05, 4.5017e-05, -8.6244e-06, 6.3227e-07, -1.6978e-08),
    13: (-89.496, -7.8628e-03, -1.651e-02, 1.1017e-02, -3.9798e-03, 8.3705e-04, -1.0364e-04, 7.4313e-06, -2.8449e-07, 4.4705e-09),
    14: (-3.1735, -2.3562e-02, -1.2997e-02, 6.0696e-03, -1.2912e-03, 1.6681e-04, -1.3604e-05, 6.8417e-07, -1.9402e-08, 2.3746e-10),
    15: (0.052142, -2.8714e-03, -1.5296e-02, 6.3657e-03, -1.3211e-03, 1.6007e-04, -1.1846e-05, 5.3102e-07, -1.3314e-08, 1.4369e-10),
    16: (-15.89, -8.9473e-02, 3.5597e-02, -7.3453e-03, 9.1416e-04, -7.2043e-05, 3.6344e-06, -1.1411e-07, 2.0349e-09, -1.5761e-11),
    17: (-60.54, -5.4531e-02, 1.9664e-02, -3.9489e-03, 4.8044e-04, -3.6881e-05, 1.79e-06, -5.3084e-08, 8.7587e-10, -6.1537e-12),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US12061319B2/embodiment-2")
lens.surfaces.add(index=0, thickness=INF)
for i, (radius, thickness, glass) in enumerate(ROWS, start=1):
    extra = {}
    if i in ASPHERES:
        conic, *terms = ASPHERES[i]
        extra = {
            "surface_type": "even_asphere",
            "conic": conic,
            "coefficients": [0.0, *terms],  # starts with r^2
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
lens.fields.add(y=HALF_FIELD)
lens.wavelengths.add(WAVELENGTH, is_primary=True)
lens.ray_tracer.set_aiming("robust")


def chief_ray_height(lens):
    try:
        return abs(value(lens.trace_generic(0, 1, 0, 0, WAVELENGTH).y))
    except ValueError:  # no chief ray found
        return np.nan


out = {"f": value(lens.paraxial.f2())}
out["ih"] = chief_ray_height(lens)
print(json.dumps(out))
