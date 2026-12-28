"""US12498542B2/example-15: wide-angle lens, 11 elements, 10.11 mm, f/2.81. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 12
EPD = 10.11 / 2.81

ROWS = [  # radius, thickness, (index, Abbe number)
    (46.5796, 2.665, (1.804, 46.53)),  # 1
    (14.5286, 7.085, None),
    (100.4029, 1.0, (1.713, 53.94)),
    (13.3093, 1.5859, None),
    (11.6201, 6.6094, (1.963, 24.11)),  # 5
    (11.1361, 3.2225, None),
    (-211.5439, 1.1317, (1.75501, 51.16)),
    (19.552, 0.4207, None),
    (13.6313, 4.2464, (2.001, 29.14)),
    (9.6943, 4.3411, (1.60311, 60.64)),  # 10
    (-11.6694, 0.4554, None),
    (INF, 0.121, None),  # 12: stop
    (13.2626, 4.1446, (1.95906, 17.47)),
    (10.3805, 1.9193, (1.6993, 51.11)),
    (16.7511, 0.7036, None),  # 15
    (-52.8988, 2.05, (1.88202, 37.22)),
    (-9.2953, 0.4941, None),
    (-7.9226, 1.9557, (1.68893, 31.07)),
    (49.3708, 7.5555, (1.59522, 67.73)),
    (-11.7741, 14.1498, None),  # 20
]

ASPHERES = {  # surface: K, A3, A4, ... A16
    3: (-20.424272, 4.1350121e-04, 3.7126709e-04, 4.9073745e-04, -1.6446094e-04, 1.741055e-05, -4.0732026e-07, -1.4670519e-08, -4.4833456e-09, 4.2335551e-10, -2.4754104e-11, 9.5615642e-12, -1.3307023e-12, 7.3309814e-14, -1.4681708e-15),
    4: (0.5705461, 4.1221891e-04, 1.1745425e-03, -4.670034e-04, 3.9394552e-04, -1.4263e-04, 2.3258084e-05, -1.5630473e-06, -2.4923273e-08, 1.3549355e-08, -2.3078203e-09, 3.4497143e-10, -3.024353e-11, 1.2827947e-12, -1.999096e-14),
    7: (-14.192227, 9.5840494e-05, -1.4390999e-04, -1.02164e-04, 2.8697851e-05, -1.2429873e-06, -6.8278086e-07, 1.3100234e-08, 1.9687314e-08, -2.3446223e-09, 2.2877255e-09, -8.5654087e-10, 1.299478e-10, -9.6247446e-12, 3.1326229e-13),
    8: (-3.4377951, -4.1723591e-06, 1.2762347e-04, -3.6712678e-04, 1.6247211e-04, -2.659852e-05, -2.8363711e-06, 1.5209056e-06, -5.922988e-08, -3.7018273e-08, 4.9005619e-09, -5.3116523e-11, -8.5084044e-12, -2.1938069e-12, 2.1069276e-13),
    16: (4.8949378, -3.8662869e-04, 5.388605e-04, -2.8013063e-04, 1.0195699e-04, -1.6970695e-05, -4.5389813e-07, 6.2251975e-07, 9.8167649e-09, -1.0124082e-08, -5.554057e-09, 1.515415e-09, -1.0902059e-10, 1.6262273e-11, -2.4621394e-12),
    17: (0.1735212, 1.6319367e-04, -2.2291241e-05, 2.0429936e-04, -1.1600962e-04, 3.8756835e-05, -5.7254814e-06, 6.7450662e-09, 1.063022e-07, -2.4346747e-09, -9.0274487e-10, -3.2194027e-10, 8.0836665e-11, -1.0845132e-12, -2.0066424e-13),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US12498542B2/example-15")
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
