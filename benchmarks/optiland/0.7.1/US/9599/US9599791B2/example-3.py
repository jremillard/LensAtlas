"""US9599791B2/example-3: miniature camera lens, 5 elements, 4.206 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 3
EPD = 4.206 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius, thickness, (index, Abbe number)
    (1.53406, 0.44, (1.54488, 54.87)),  # 1
    (238.65781, 0.042, None),
    (INF, 0.155, None),  # 3: stop
    (-2.96613, 0.2, (1.63351, 23.63)),
    (-759.80458, 0.403, None),  # 5
    (-664.50068, 0.537, (1.54488, 54.87)),
    (-3.95955, 0.466, None),
    (-2.70063, 0.673, (1.54488, 54.87)),
    (-1.79191, 0.99, None),
    (-1.88428, 0.2, (1.54488, 54.87)),  # 10
    (5.489, 0.324, None),
    (INF, 0.221, (1.51633, 64.14)),
    (INF, 0.149, None),
]

ASPHERES = {  # surface: K, A4, A5, A6, A7, A8, A9
    1: (-1.66743609, 1.0899521e-01, -2.292919e-01, 5.9133435e-01, -7.0084991e-01, 3.9278956e-01, -5.6994481e-02),
    2: (-4.2005614, -1.8833678e-04, 1.9145208e-01, -6.4692458e-01, 1.0544654e+00, -8.2799922e-01, 2.5229977e-01),
    4: (-17.630169, 5.4942037e-02, 2.2208239e-01, -6.0925697e-01, 5.7762477e-01, -9.5799443e-02, -9.7930725e-02),
    5: (48.999992, 2.450784e-01, -5.9545797e-01, 1.7086889e+00, -2.6366571e+00, 1.9688045e+00, -4.58849e-01),
    6: (9.000009, -1.0412856e-01, -1.9261653e-01, 4.4038884e-01, -3.8059883e-01, -8.5993869e-02, 2.4303519e-01),
    7: (-0.37035704, -1.0759232e-01, -2.3308625e-01, 6.8227317e-01, -1.0608557e+00, 8.2955756e-01, -2.4111249e-01),
    8: (4.2145846, -1.3597497e-02, -5.0834909e-01, 1.5418859e+00, -2.3526786e+00, 1.8336907e+00, -5.4268502e-01),
    9: (-1.36638218, -2.0560492e-02, -9.9743182e-02, 3.1416827e-01, -4.6557181e-01, 3.4760375e-01, -9.8202444e-02),
    10: (-6.5038738, -3.9556154e-01, 3.9329205e-01, -1.6565349e-01, 1.0766008e-01, -9.4354031e-02, 2.7657063e-02),
    11: (-10.8708388, -3.3750506e-01, 4.620523e-01, -3.1898802e-01, 1.3786157e-01, -4.047755e-02, 5.8794457e-03),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US9599791B2/example-3")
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
# From surface 11, the last one with power, with the plates as thickness / index.
out["bf"] = paraxial_focus(lens) + (
    sum(t / (glass[0] if glass else 1) for _, t, glass in ROWS[10:-1])
)
print(json.dumps(out))
