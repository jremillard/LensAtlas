"""US12498542B2/example-13: wide-angle lens, 11 elements, 8.3 mm, f/2.81. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 12
EPD = 8.3 / 2.81

ROWS = [  # radius, thickness, (index, Abbe number)
    (129.4624, 2.6651, (1.48749, 70.24)),  # 1
    (16.4247, 12.3475, None),
    (59.8938, 1.0419, (1.8208, 42.71)),
    (11.381, 1.3303, None),
    (10.4133, 3.514, (1.95906, 17.47)),  # 5
    (8.9278, 3.1745, None),
    (195.5923, 1.3908, (1.62041, 60.29)),
    (32.4418, 0.0929, None),
    (17.37, 7.0906, (1.85478, 24.8)),
    (13.0695, 2.6567, (1.57135, 52.95)),  # 10
    (-13.1071, 0.4, None),
    (INF, 0.4, None),  # 12: stop
    (12.1781, 4.166, (1.95906, 17.47)),
    (8.461, 2.1354, (1.7725, 49.6)),
    (15.198, 0.6205, None),  # 15
    (-116.0786, 2.5716, (1.88202, 37.22)),
    (-9.2658, 0.6469, None),
    (-8.3021, 0.9, (1.78472, 25.68)),
    (-28.0069, 4.7777, (1.603, 65.44)),
    (-12.5897, 11.2066, None),  # 20
]

ASPHERES = {  # surface: K, A3, A4, ... A16
    3: (-4.5869726, 6.0565617e-04, 4.0058556e-04, 4.915005e-04, -1.6424571e-04, 1.7436561e-05, -4.0846996e-07, -1.4881424e-08, -4.4867721e-09, 4.141124e-10, -2.3694176e-11, 9.5673599e-12, -1.3330085e-12, 7.2981485e-14, -1.44228e-15),
    4: (0.2565057, 3.2731996e-04, 1.3732795e-03, -4.7462531e-04, 3.9334042e-04, -1.4273778e-04, 2.3264456e-05, -1.563577e-06, -2.4600039e-08, 1.3611108e-08, -2.3128491e-09, 3.4382477e-10, -3.0293786e-11, 1.2847415e-12, -1.9073128e-14),
    7: (1.9659138, 1.2313533e-04, -1.2794717e-04, -1.3163346e-04, 4.1386666e-05, -2.4884962e-06, -7.5599122e-07, -3.6483641e-08, 3.1940004e-08, -2.8152336e-09, 2.5878396e-09, -9.3021411e-10, 1.324638e-10, -9.4173903e-12, 3.187889e-13),
    8: (-3.5250994, 1.9910093e-07, 3.7883573e-05, -3.4236498e-04, 1.6572313e-04, -2.8874989e-05, -3.0190377e-06, 1.599919e-06, -5.0318247e-08, -3.7478459e-08, 4.3925484e-09, -8.7804113e-11, 5.8551798e-12, -1.1728234e-12, -5.1304679e-16),
    16: (5.5410931, -2.7383853e-04, 4.6022941e-04, -2.6822937e-04, 1.0289485e-04, -1.6018246e-05, -6.0367905e-07, 6.1531459e-07, 1.2309606e-08, -9.5272719e-09, -5.710154e-09, 1.4929805e-09, -1.0951891e-10, 1.6278686e-11, -2.4144136e-12),
    17: (0.0320277, 1.8791439e-04, 1.3917692e-05, 2.0671211e-04, -1.1669014e-04, 3.9732932e-05, -5.8479551e-06, 1.0266116e-08, 1.0201898e-07, 1.5352027e-10, -9.2734989e-10, -3.8133843e-10, 7.4832495e-11, -8.276414e-13, -5.5276678e-14),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US12498542B2/example-13")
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
