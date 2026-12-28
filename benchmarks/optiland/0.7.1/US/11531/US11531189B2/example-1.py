"""US11531189B2/example-1: wide-angle lens, 8 elements, 4.16 mm, f/2.36. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 4.16 / 2.36
HALF_FIELD = 50.5

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.1136, None),  # 1: stop
    (2.8511, 0.2744, (1.55, 56.11)),
    (3.3802, 0.0866, None),
    (2.7, 0.2305, (1.67, 20.4)),
    (2.8, 0.2038, None),  # 5
    (-60.8528, 0.5386, (1.76, 45.6)),
    (-2.0402, 0.025, None),
    (5.8253, 0.2, (1.67, 20.4)),
    (2.5706, 0.7661, None),
    (-2.0052, 0.2025, (1.55, 56.11)),  # 10
    (-2.7335, 0.1961, None),
    (-1.3129, 0.4242, (1.55, 56.11)),
    (-1.287, 0.025, None),
    (3.1342, 0.7035, (1.64, 25.92)),
    (4.0563, 0.7409, None),  # 15
    (-8.2533, 0.3, (1.55, 23.84)),
    (6.2335, 0.5859, None),
    (INF, 0.11, (1.52, 64.17)),
    (INF, 0.187, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    2: (3.5568, -6.4943e-02, 1.4761e-01, -1.1619e+00, 4.9048e+00, -1.2659e+01, 2.0242e+01, -1.9546e+01, 1.0447e+01, -2.3749e+00),
    3: (-27.5788, -6.7824e-03, -2.6937e-01, 1.7303e+00, -7.6773e+00, 2.1909e+01, -3.892e+01, 4.1558e+01, -2.4226e+01, 5.85e+00),
    4: (-3.6048, -1.1225e-01, -6.7322e-03, -2.6142e-01, 1.3685e+00, -4.4649e+00, 9.5608e+00, -1.2856e+01, 9.7107e+00, -3.1604e+00),
    5: (1.4599, -5.8676e-02, -1.6966e-01, 7.9734e-01, -3.0026e+00, 7.1247e+00, -1.0558e+01, 9.4519e+00, -4.69e+00, 9.8681e-01),
    6: (99.0, -2.2299e-02, 1.7365e-02, -8.5743e-02, 1.329e-01, 7.4888e-02, -5.8302e-01, 8.4386e-01, -5.2678e-01, 1.2519e-01),
    7: (-0.1904, -1.8118e-02, 6.7292e-02, -2.2416e-01, 2.4188e-01, -5.8259e-02, -9.4352e-02, 6.9236e-02, -4.4645e-03, -3.949e-03),
    8: (13.7259, -1.7879e-01, 4.0774e-01, -9.6596e-01, 1.4889e+00, -1.5501e+00, 1.0857e+00, -4.8315e-01, 1.2226e-01, -1.3413e-02),
    9: (-0.5113, -1.8354e-01, 2.9214e-01, -4.634e-01, 5.0785e-01, -3.7189e-01, 1.775e-01, -4.9619e-02, 6.3145e-03, -8.4977e-05),
    10: (-0.016, -2.3462e-01, 5.2151e-01, -1.1905e+00, 2.0374e+00, -2.1238e+00, 1.3775e+00, -5.5426e-01, 1.2771e-01, -1.2929e-02),
    11: (-0.2236, -2.2307e-01, 4.5036e-01, -7.0724e-01, 7.6022e-01, -4.8634e-01, 1.8672e-01, -4.3048e-02, 5.6168e-03, -3.2982e-04),
    12: (-1.081, 2.2394e-01, -1.7879e-01, 1.745e-01, -1.9064e-01, 1.6209e-01, -8.856e-02, 2.9081e-02, -5.2627e-03, 4.0397e-04),
    13: (-1.0021, 1.5104e-01, -2.1992e-01, 2.8353e-01, -2.1206e-01, 9.9205e-02, -3.0006e-02, 5.7605e-03, -6.4699e-04, 3.2782e-05),
    14: (-0.6308, -1.0018e-01, -1.2424e-02, 4.3826e-02, -2.5701e-02, 8.1114e-03, -1.5976e-03, 2.0004e-04, -1.4792e-05, 4.9375e-07),
    15: (-58.5492, 2.0637e-03, -3.934e-02, 2.9513e-02, -1.0719e-02, 2.2858e-03, -3.031e-04, 2.4765e-05, -1.1489e-06, 2.3249e-08),
    16: (0.6124, -5.3845e-03, 5.2523e-03, -1.7555e-03, 2.9635e-04, -2.6996e-05, 1.3275e-06, -3.1164e-08, 1.6013e-10, 3.6984e-12),
    17: (-0.6602, -2.4149e-02, 9.1168e-03, -2.6883e-03, 4.7519e-04, -5.4557e-05, 4.1244e-06, -1.9561e-07, 5.2138e-09, -5.9154e-11),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8, 5: 10, 6: 12, 7: 14, 8: 16}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle=0.0, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US11531189B2/example-1")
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
