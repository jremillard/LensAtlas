"""US12210140B2/embodiment-3: miniature camera lens, 6 elements, 3.265 mm, f/2.4. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 3.265 / 2.4
HALF_FIELD = 39.0

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.053, None),  # 1: stop
    (2.48, 0.435, (1.5422, 50.38)),
    (-28.272, 0.249, None),
    (3.818, 0.3, (1.6713, 19.24)),
    (2.196, 0.196, None),  # 5
    (7.106, 0.642, (1.5352, 56.09)),
    (-4.041, 0.269, None),
    (-1.205, 0.304, (1.6713, 19.24)),
    (-1.715, 0.064, None),
    (3.797, 0.586, (1.5352, 56.09)),  # 10
    (-6.951, 0.016, None),
    (0.952, 0.388, (1.5489, 46.02)),
    (0.627, 0.355, None),
    (INF, 0.21, (1.5163, 64.14)),
    (INF, 0.64, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    2: (-1.747, -4.1227e-02, 1.6334e-01, -2.4876e+00, 1.7353e+01, -7.6237e+01, 2.1003e+02, -3.5397e+02, 3.3311e+02, -1.3386e+02),
    3: (30.0, -1.4247e-01, 2.6273e-01, -2.9692e+00, 1.9618e+01, -8.0704e+01, 2.0446e+02, -3.1027e+02, 2.5788e+02, -8.9906e+01),
    4: (-2.8104, -2.1584e-01, 1.5707e-01, -1.8399e-01, -2.527e-02, 7.6396e-01, -7.314e-01, -1.2097e+00, 2.5616e+00, -1.2219e+00),
    5: (-0.61498, -2.2646e-01, 3.1495e-01, -1.2023e+00, 4.3024e+00, -1.1277e+01, 1.9441e+01, -2.0706e+01, 1.2346e+01, -3.1203e+00),
    6: (8.5427, -1.2621e-01, 1.9311e-01, -8.4302e-01, 2.7281e+00, -6.7227e+00, 1.1033e+01, -1.1559e+01, 7.0141e+00, -1.8284e+00),
    7: (1.1779, -2.3318e-01, 4.0263e-01, -7.4799e-01, 9.6518e-01, -9.1371e-01, 4.8851e-01, -1.2806e-01, 4.0765e-02, -1.5585e-02),
    8: (-0.010959, -4.3851e-01, 2.2147e+00, -5.424e+00, 9.4173e+00, -1.1696e+01, 9.725e+00, -4.894e+00, 1.279e+00, -1.1565e-01),
    9: (-0.36387, -4.7488e-01, 1.7231e+00, -4.045e+00, 6.8584e+00, -8.1944e+00, 6.5357e+00, -3.2549e+00, 9.0878e-01, -1.081e-01),
    10: (0.32166, 1.828e-01, -4.5364e-01, 4.6284e-01, -2.3499e-01, -1.3822e-02, 7.0186e-02, -3.1187e-02, 5.7661e-03, -4.3264e-04),
    11: (11.34, 5.0417e-01, -1.1526e+00, 1.511e+00, -1.2405e+00, 6.5014e-01, -2.1861e-01, 4.5682e-02, -5.3974e-03, 2.7564e-04),
    12: (-3.9401, -3.3357e-01, -3.624e-02, 2.4244e-01, -1.6662e-01, 5.4987e-02, -9.7207e-03, 8.5428e-04, -2.364e-05, -6.6976e-07),
    13: (-3.189, -2.7306e-01, 2.0204e-01, -1.0019e-01, 3.1328e-02, -5.0803e-03, 1.7016e-05, 1.4052e-04, -2.1682e-05, 1.0859e-06),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8, 5: 10, 6: 12}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle=0.0, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US12210140B2/embodiment-3")
    lens.surfaces.add(index=0, thickness=INF)
    for i, (radius, thickness, glass) in enumerate(table, start=1):
        extra = {}
        number = first + i - 1  # in the lens
        if number in ASPHERES:
            conic, *terms = ASPHERES[number]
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
            is_stop=i == stop,
            **extra,
        )
    lens.surfaces.add(index=len(table) + 1)
    lens.set_aperture("EPD", epd)
    lens.fields.set_type("angle")
    lens.fields.add(y=0)
    lens.fields.add(y=angle)
    lens.wavelengths.add(WAVELENGTH, is_primary=True)
    return lens


def chief_ray_height(lens):
    lens.ray_tracer.set_aiming("robust")
    try:
        return abs(value(lens.trace_generic(0, 1, 0, 0, WAVELENGTH).y))
    except ValueError:  # no chief ray found
        return np.nan


lens = build(ROWS, EPD, HALF_FIELD)
out = {"f": value(lens.paraxial.f2())}
out["ih"] = chief_ray_height(lens)
for number, front in ELEMENTS.items():
    radius, thickness, _ = ROWS[front]  # the rear surface, with air behind it
    pair = [ROWS[front - 1], (radius, thickness, None)]
    out[f"f_element{number}"] = value(build(pair, 0.1, first=front, stop=1).paraxial.f2())
print(json.dumps(out))
