"""US12411313B2/example-4: wide-angle lens, 15 elements, 14.42 mm, f/1.82. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 13
EPD = 14.42 / 1.82

ROWS = [  # radius, thickness, (index, Abbe number)
    (20.524, 0.81, (2, 16.63)),  # 1
    (12.7778, 5.5601, None),
    (44.4376, 1.5, (1.58313, 59.38)),
    (20.6701, 8.9303, None),
    (-22.5924, 0.85, (2, 15)),  # 5
    (-42.1243, 1.988, (1.82717, 45.28)),
    (-24.9265, 2.1369, None),
    (-23.9247, 0.79, (1.497, 81.61)),
    (30.8941, 3.6843, (1.95246, 20.43)),
    (-52.3892, 0.1, None),  # 10
    (46.2776, 2.0, (1.75904, 31.41)),
    (356.4691, 2.5002, None),
    (INF, 5.3438, None),  # 13: stop
    (-27.1695, 0.75, (1.67661, 31.83)),
    (52.0718, 4.0669, (1.59282, 68.62)),  # 15
    (-28.832, 3.642, None),
    (18.7761, 6.9345, (1.55032, 75.5)),
    (-18.3304, 0.75, (1.90219, 35.99)),
    (-28.5361, 1.3695, None),
    (21.4595, 5.3112, (1.497, 81.61)),  # 20
    (-30.7895, 0.68, (1.84617, 22.69)),
    (28.8892, 1.9336, None),
    (-964.6081, 1.0002, (1.8061, 40.73)),
    (-332.3014, 4.1083, None),
    (-71.4174, 1.0002, (1.48001, 65.77)),  # 25
    (-70.6982, 8.0, None),
    (INF, 2.85, (1.5168, 64.2)),
    (INF, 1.3848, None),
]

ASPHERES = {  # surface: K, A3, A4, ... A20
    3: (0.0, 5.0194545e-20, 1.9412881e-04, 9.3178648e-06, -8.9705659e-06, 1.0019921e-06, 2.271376e-07, -5.123632e-08, -2.4900387e-09, 1.1376077e-09, -4.4427985e-12, -1.391106e-11, 4.0816547e-13, 9.6878769e-14, -4.2966145e-15, -3.6027894e-16, 1.9564767e-17, 5.55657e-19, -3.4176773e-20),
    4: (0.0, -8.8519203e-20, 2.0943253e-04, -5.5306529e-06, -5.3030804e-06, 1.0392855e-06, 1.0113143e-07, -4.3335232e-08, -9.0586716e-10, 9.9286808e-10, -7.4396643e-12, -1.3730007e-11, 3.0717523e-13, 1.1420215e-13, -3.6549432e-15, -5.2754317e-16, 2.0733033e-17, 1.041953e-18, -4.7511326e-20),
    11: (5.103584, -1.7606644e-20, -9.9485501e-06, 5.3862387e-06, -1.5096341e-06, -2.5546939e-07, 2.3020202e-07, -1.9732329e-08, -1.1444393e-08, 2.0388331e-09, 2.4630542e-10, -7.1361833e-11, -1.4668283e-12, 1.2321755e-12, -2.867564e-14, -1.0610194e-14, 5.0528911e-16, 3.6461992e-17, -2.2959531e-18),
    12: (2.1749954, 0.0, 2.9406304e-06, 1.0603021e-05, -5.3466434e-06, 7.3938273e-07, 3.0917401e-07, -9.8305062e-08, -4.9431997e-09, 4.3265009e-09, -1.2384711e-10, -9.9078746e-11, 6.4071037e-12, 1.2621439e-12, -1.0840408e-13, -8.4650363e-15, 8.4929036e-16, 2.3288574e-17, -2.5914029e-18),
    23: (0.0, 1.2803671e-19, 4.3035916e-06, -3.5170346e-05, 7.925329e-06, 5.9125322e-07, -3.7803541e-07, 6.8174627e-09, 9.3180123e-09, -4.765039e-10, -1.4818668e-10, 8.8301342e-12, 1.7240345e-12, -8.0840048e-14, -1.6174422e-14, 3.6525793e-16, 1.0971224e-16, -6.341644e-19, -3.5895584e-19),
    24: (0.0, 5.6644032e-20, 8.2238431e-05, -6.0504547e-06, -7.0263093e-06, 2.8710411e-06, 1.0836562e-07, -1.6253335e-07, 6.9750056e-09, 4.745825e-09, -3.703262e-10, -8.2558392e-11, 8.1372206e-12, 8.7263985e-13, -9.8083584e-14, -5.2483234e-15, 6.4240505e-16, 1.3890126e-17, -1.802564e-18),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US12411313B2/example-4")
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
# From surface 26, the last one with power, with the plates as thickness / index.
out["bf"] = paraxial_focus(lens) + (
    sum(t / (glass[0] if glass else 1) for _, t, glass in ROWS[25:-1])
)
print(json.dumps(out))
