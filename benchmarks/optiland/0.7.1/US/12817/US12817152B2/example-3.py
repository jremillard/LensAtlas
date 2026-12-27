"""US12817152B2/example-3: camera lens, 9 elements, 50.911 mm, f/3.6. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 4
EPD = 50.911 / 3.6

ROWS = [  # radius, thickness, (index, Abbe number)
    (14.89571, 1.01, (1.80809, 22.76)),  # 1
    (11.53053, 3.196, (1.883, 39.22)),
    (28.06364, 1.623, None),
    (INF, 2.282, None),  # 4: stop
    (-218.63323, 2.0, (1.801, 34.97)),  # 5
    (9.72911, 3.116, (1.497, 81.54)),
    (-72.45726, 0.5, None),
    (32.17903, 1.84, (1.95375, 32.32)),
    (-181.86065, 1.01, (1.51633, 64.14)),
    (32.71795, 10.273, None),  # 10
    (-10.88741, 1.531, (1.51633, 64.06)),
    (-17.38213, 2.0, None),
    (-33.34231, 1.2, (1.51742, 52.19)),
    (-66.78444, 0.5, None),
    (-358551.77767, 4.268, (2.001, 29.13)),  # 15
    (-70.67099, 13.673, None),
]

ASPHERES = {  # surface: K, A4, A5, ... A20
    11: (0.0, -1.4272788e-04, 4.5775275e-05, -4.2457107e-06, -1.3675927e-07, 3.1190028e-08, 2.6913736e-09, -6.2367099e-11, -2.303881e-11, -2.1218507e-12, 1.3121289e-13, 1.4537827e-14, 9.4327119e-16, 1.7400649e-17, 2.7981814e-18, -7.2125867e-19, -2.8067262e-19, 2.3523357e-20),
    12: (0.0, -9.0347068e-05, 2.023397e-05, -1.6463777e-06, -1.3141754e-08, 7.2716265e-09, 3.5481615e-10, -3.7589068e-11, 4.6851638e-14, -1.5445871e-13, -6.4297081e-15, 7.7763996e-16, 1.2418402e-16, 6.1680941e-18, -2.8410228e-19, -6.8967984e-20, -4.3899327e-21, 4.7260388e-22),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US12817152B2/example-3")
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
out["bf"] = paraxial_focus(lens)
print(json.dumps(out))
