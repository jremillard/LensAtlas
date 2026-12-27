"""US12693497B2/table-5: miniature camera lens, 7 elements, 6.41 mm, f/1.59. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 6.41 / 1.59
HALF_FIELD = 42.93

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.982, None),  # 1: stop
    (2.53, 1.012, (1.4959, 81.65)),
    (7.163, 0.364, None),
    (6.117, 0.284, (1.67, 19.39)),
    (5.026, 0.46, None),  # 5
    (79.669, 0.423, (1.5444, 55.82)),
    (-39.543, 0.191, None),
    (17.73, 0.3, (1.67, 19.39)),
    (10.148, 0.576, None),
    (137.672, 0.616, (1.5661, 37.71)),  # 10
    (5.514, 0.211, None),
    (1.965, 0.635, (1.5444, 55.82)),
    (12.001, 1.172, None),
    (-5.252, 0.465, (1.5346, 55.69)),
    (5.929, 0.452, None),  # 15
    (INF, 0.11, (1.5168, 64.17)),
    (INF, 0.391, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A30
    2: (-0.17673, 1.4863e-04, 4.3537e-03, -6.6541e-03, 6.6617e-03, -4.1e-03, 1.5797e-03, -3.7132e-04, 4.8785e-05, -2.7581e-06, 0.0, 0.0, 0.0, 0.0, 0.0),
    3: (-18.82, 2.8161e-03, -8.0212e-04, -6.8273e-05, 3.3019e-04, -2.8715e-04, 1.3606e-04, -3.7101e-05, 5.5544e-06, -3.7093e-07, 0.0, 0.0, 0.0, 0.0, 0.0),
    4: (-17.991, -6.1639e-03, 1.174e-03, -2.0678e-03, 3.7629e-03, -2.5095e-03, 9.8318e-04, -2.2216e-04, 2.6495e-05, -1.2299e-06, 0.0, 0.0, 0.0, 0.0, 0.0),
    5: (-5.2245, -5.6566e-03, -2.3586e-04, 7.2293e-03, -1.1373e-02, 1.2391e-02, -7.9981e-03, 3.0645e-03, -6.4389e-04, 5.8154e-05, 0.0, 0.0, 0.0, 0.0, 0.0),
    6: (-3.8656, -3.2539e-03, -9.9928e-03, 1.0415e-02, -1.0853e-02, 7.1266e-03, -3.0014e-03, 7.9104e-04, -1.1735e-04, 7.4104e-06, 0.0, 0.0, 0.0, 0.0, 0.0),
    7: (-5.825, -1.2105e-02, 7.0958e-04, -8.2915e-03, 1.1782e-02, -1.0503e-02, 5.5951e-03, -1.7659e-03, 3.0835e-04, -2.3119e-05, 0.0, 0.0, 0.0, 0.0, 0.0),
    8: (91.787, -5.4944e-02, 1.9607e-02, -3.1226e-02, 3.2474e-02, -2.2443e-02, 9.79e-03, -2.6084e-03, 3.9001e-04, -2.52e-05, 0.0, 0.0, 0.0, 0.0, 0.0),
    9: (-83.074, -3.5644e-02, 1.4641e-02, -1.8443e-02, 1.4926e-02, -7.9551e-03, 2.7026e-03, -5.5885e-04, 6.3743e-05, -3.0307e-06, 0.0, 0.0, 0.0, 0.0, 0.0),
    10: (98.204, -3.8643e-02, 2.8164e-02, -1.8406e-02, 8.7398e-03, -3.0016e-03, 6.9384e-04, -1.0138e-04, 8.3935e-06, -2.9674e-07, 0.0, 0.0, 0.0, 0.0, 0.0),
    11: (-99.0, -1.1036e-01, 4.9727e-02, -1.8734e-02, 5.7872e-03, -1.3512e-03, 2.1743e-04, -2.1949e-05, 1.2324e-06, -2.9246e-08, 0.0, 0.0, 0.0, 0.0, 0.0),
    12: (-5.7434, -3.0252e-03, -2.3033e-04, -1.8331e-03, 4.5131e-04, -4.5695e-05, 2.3151e-06, -5.4124e-08, 2.3078e-10, 7.6639e-12, 0.0, 0.0, 0.0, 0.0, 0.0),
    13: (-87.215, 6.5717e-02, -2.5391e-02, 4.5895e-03, -4.8725e-04, 2.9652e-05, -7.9038e-07, -1.1815e-08, 1.2559e-09, -2.2074e-11, 0.0, 0.0, 0.0, 0.0, 0.0),
    14: (-0.67344, -4.7519e-02, 2.0959e-02, -4.6718e-03, 7.3098e-04, -9.015e-05, 9.1124e-06, -7.3938e-07, 4.6039e-08, -2.1036e-09, 6.7422e-11, -1.4264e-12, 1.7836e-14, -9.9705e-17, 2.9921e-25),
    15: (-33.458, -2.556e-02, 5.5346e-03, -3.8812e-04, -9.9651e-05, 2.6483e-05, -2.8691e-06, 1.7307e-07, -5.6755e-09, 4.6602e-11, 4.3535e-12, -2.1963e-13, 5.2229e-15, -6.8339e-17, 3.9754e-19),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8, 5: 10, 6: 12, 7: 14}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle=0.0, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US12693497B2/table-5")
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
