"""US9274319B2/example-5: miniature camera lens, 5 elements, 3.789 mm, f/2.04. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 3.789 / 2.04

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.262, None),  # 1: stop
    (1.41353, 0.658, (1.54488, 54.87)),
    (-10.79696, 0.092, None),
    (-2.44956, 0.263, (1.6335, 23.62)),
    (56.69982, 0.249, None),  # 5
    (5.10382, 0.264, (1.6335, 23.62)),
    (8.42791, 0.367, None),
    (-1.96203, 0.525, (1.54488, 54.87)),
    (-1.14051, 0.458, None),
    (7.73493, 0.354, (1.54488, 54.87)),  # 10
    (1.4035, 0.408, None),
    (INF, 0.21, (1.51633, 64.14)),
    (INF, 0.547, None),
]

ASPHERES = {  # surface: K, A4, A5, ... A16
    2: (-0.83649388, -1.5566968e-01, -5.4479688e-01, 1.2204184e+01, -5.2414055e+01, 9.5504435e+01, -5.3867309e+01, -2.9048099e+01, -1.0915593e+02, 4.7727873e+02, -6.271273e+02, 3.8091682e+02, -9.8632806e+01, 5.0298914e+00),
    3: (-7.8991586, -1.7195914e-02, 1.4166815e+00, -1.2623386e+01, 6.5028371e+01, -1.8210089e+02, 2.3973878e+02, -5.417353e+01, -1.1803718e+01, -8.220514e+02, 2.1459208e+03, -2.3628738e+03, 1.26452e+03, -2.7101601e+02),
    4: (-3.9718839, 5.2636053e-01, -3.2364423e-01, 3.1910603e+00, -3.2720125e+01, 1.0577862e+02, -1.3000851e+02, -1.6310754e+01, 1.627168e+02, -5.0846767e+01, -1.0321592e+02, 2.5138387e+01, 7.2998915e+01, -3.6760188e+01),
    5: (-11.000009, 3.1821423e-01, 1.9394976e-01, -2.457717e+00, 6.8918886e+00, -7.1195733e+00, -7.7717931e+00, 2.4337175e+01, -1.1976929e+01, -9.4145239e+00, 7.3409114e-02, 1.6590317e+01, -1.1458086e+01, 1.9943686e+00),
    6: (-1.34432593, 1.4354066e-01, -7.1394042e-01, 1.2645805e-01, -6.7828458e+00, 4.2774204e+01, -8.3703616e+01, 4.5021526e+01, 2.1640985e+01, 2.693312e+01, -6.0502441e+01, -6.5549028e+01, 1.3589402e+02, -5.5641609e+01),
    7: (-7.2066909, 1.0713384e-01, -2.8715051e-01, -9.4973563e-01, 1.5020412e+00, 4.2800807e+00, -1.0517606e+01, 6.7258096e+00, -1.556572e+01, 4.8158682e+01, -5.4224902e+01, 1.8999999e+01, 5.3779358e+00, -3.7050255e+00),
    8: (-0.11643811, -1.3113958e-01, -3.8225567e-01, 7.5306156e+00, -2.8847792e+01, 3.8828662e+01, 4.3033368e+01, -2.3464563e+02, 3.4789319e+02, -1.8910847e+02, -9.6603393e+01, 2.0356861e+02, -1.1426899e+02, 2.313524e+01),
    9: (-1.25263117, 3.2259942e-01, -2.3108093e+00, 9.2093818e+00, -2.2016773e+01, 3.0140955e+01, -1.7064024e+01, -8.8639504e+00, 1.6993878e+01, -3.1258182e+00, -8.04203e+00, 6.6478805e+00, -2.1015355e+00, 2.4705859e-01),
    10: (7.4921599, -3.856786e-01, 5.6565807e-02, 4.208826e-01, -1.7249926e-01, -1.464867e-01, -2.1284628e-02, 1.072017e-01, 5.6584158e-03, -3.0714008e-02, -1.7346354e-03, 7.0669032e-03, -1.6976411e-03, 8.3775698e-05),
    11: (-1.2029798, -8.380871e-01, 1.9777765e+00, -5.1759204e+00, 1.1383054e+01, -1.7419787e+01, 1.8876101e+01, -1.5129497e+01, 9.1717063e+00, -4.1754698e+00, 1.378131e+00, -3.089558e-01, 4.1793744e-02, -2.5625462e-03),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US9274319B2/example-5")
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
