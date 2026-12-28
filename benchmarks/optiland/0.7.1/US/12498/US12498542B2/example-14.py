"""US12498542B2/example-14: wide-angle lens, 11 elements, 9.13 mm, f/2.83. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 12
EPD = 9.13 / 2.83

ROWS = [  # radius, thickness, (index, Abbe number)
    (62.247, 2.6667, (1.6516, 58.54)),  # 1
    (15.5016, 10.2153, None),
    (75.9439, 1.0085, (1.4971, 81.56)),
    (10.3863, 1.9499, None),
    (10.309, 3.8452, (1.89286, 20.36)),  # 5
    (7.9843, 3.1987, None),
    (42.1177, 1.0802, (1.4971, 81.56)),
    (12.4214, 0.0396, None),
    (12.2972, 4.8497, (1.95375, 32.32)),
    (8.6745, 3.8756, (1.59522, 67.73)),  # 10
    (-12.7051, 1.3342, None),
    (INF, 0.4, None),  # 12: stop
    (12.1949, 3.0045, (1.963, 24.11)),
    (7.9499, 1.759, (1.83481, 42.74)),
    (14.2937, 0.6221, None),  # 15
    (-982.2347, 2.4618, (1.72903, 54.04)),
    (-10.4877, 6.0886, None),
    (-7.6369, 0.9, (1.95906, 17.47)),
    (-11.6814, 4.3531, (1.59551, 39.24)),
    (-9.7179, 4.8126, None),  # 20
]

ASPHERES = {  # surface: K, A3, A4, ... A16
    3: (-4.1691071, 7.9481339e-04, 4.4898246e-04, 4.804431e-04, -1.6441091e-04, 1.7397996e-05, -4.073594e-07, -1.5121182e-08, -4.4932834e-09, 4.2233396e-10, -2.4120581e-11, 9.5957931e-12, -1.330766e-12, 7.2463565e-14, -1.4264631e-15),
    4: (0.2881258, 3.4595237e-04, 1.4048355e-03, -4.7519366e-04, 3.9242054e-04, -1.4261593e-04, 2.3221122e-05, -1.5584289e-06, -2.6129092e-08, 1.3843113e-08, -2.3357555e-09, 3.4418006e-10, -3.0297897e-11, 1.2992241e-12, -1.9588795e-14),
    7: (2.9411777, 2.8436788e-04, -2.6539353e-04, -8.9286177e-05, 3.3898759e-05, -9.3809682e-07, -5.5642499e-07, -6.3746641e-08, 1.4934506e-08, -1.2891572e-09, 2.4800614e-09, -8.6984359e-10, 1.325415e-10, -1.118423e-11, 4.7450066e-13),
    8: (-3.4034848, 5.551944e-05, 3.133943e-04, -3.7828407e-04, 1.6627619e-04, -2.7020811e-05, -3.0370959e-06, 1.6516143e-06, -7.4182928e-08, -4.0627842e-08, 5.9545324e-09, -3.4920368e-10, 3.1141402e-11, -1.4429495e-13, -2.5824083e-13),
    16: (865.03234, -3.9415314e-04, 6.2158307e-04, -2.9341452e-04, 9.977017e-05, -1.5562253e-05, -6.667027e-07, 6.42075e-07, 1.6157367e-08, -9.3341793e-09, -5.938707e-09, 1.4503493e-09, -1.2896523e-10, 2.0352998e-11, -2.2831914e-12),
    17: (0.070165, 3.6386638e-04, -1.2120428e-05, 2.1075901e-04, -1.1705729e-04, 3.9068841e-05, -5.8931844e-06, 2.4434108e-08, 1.0591965e-07, 2.6505217e-10, -1.1870881e-09, -3.7399054e-10, 6.463477e-11, 3.8775466e-12, -6.4585089e-13),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US12498542B2/example-14")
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
out["bf"] = paraxial_focus(lens)
print(json.dumps(out))
