"""US11487083B2/embodiment-3: wide-angle lens, 5 elements, 1.653 mm, f/2.23. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 1.653 / 2.23
HALF_FIELD = 59.9

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.869, None),  # 1: stop
    (-15.664, 0.511, (1.5444, 55.82)),
    (2.458, 0.353, None),
    (4.622, 0.819, (1.5444, 55.82)),
    (-0.86, 0.06, None),  # 5
    (-45.412, 0.21, (1.661, 20.53)),
    (4.321, 0.129, None),
    (-1.852, 0.986, (1.5444, 55.82)),
    (-0.921, 0.096, None),
    (1.161, 0.417, (1.661, 20.53)),  # 10
    (0.659, 0.5, None),
    (INF, 0.21, (1.5168, 64.17)),
    (INF, 0.292, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    2: (10.0, 2.7406e-01, -1.9504e-01, 1.3392e-01, -4.1791e-02, 3.5189e-03, 0.0, 0.0, 0.0, 0.0),
    3: (-22.0, 8.9952e-01, -1.9148e+00, 3.1481e+01, -3.1436e+02, 1.8173e+03, -5.8234e+03, 9.768e+03, -6.6154e+03, 0.0),
    4: (-10.624, 9.6907e-02, -1.1679e+00, 1.0549e+01, -5.0233e+01, 8.3762e+01, 0.0, 0.0, 0.0, 0.0),
    5: (-1.5927, 3.6301e-01, -5.9742e+00, 3.2717e+01, -1.0469e+02, 1.919e+02, -1.9089e+02, 7.9398e+01, 0.0, 0.0),
    6: (-51.0, 4.5108e-01, -7.3428e+00, 3.0429e+01, -7.26e+01, 9.777e+01, -7.013e+01, 2.1504e+01, 0.0, 0.0),
    7: (-2.2896, 5.151e-01, -4.2748e+00, 1.345e+01, -2.5213e+01, 2.7949e+01, -1.685e+01, 4.2512e+00, 0.0, 0.0),
    8: (-23.0, 2.861e-01, -4.1953e-01, 2.8936e-01, 5.2322e-02, -1.0323e-01, 0.0, 0.0, 0.0, 0.0),
    9: (-0.98897, -5.0558e-01, 2.6576e+00, -7.9804e+00, 1.5262e+01, -1.8509e+01, 1.3654e+01, -5.5e+00, 9.1772e-01, 0.0),
    10: (-10.0, -4.2727e-01, 3.0015e-01, -1.1654e-01, -1.754e-01, 2.1659e-01, -9.333e-02, 1.5771e-02, 0.0, 0.0),
    11: (-2.876, -5.0509e-01, 7.1524e-01, -7.3217e-01, 5.0464e-01, -2.3263e-01, 7.0166e-02, -1.3151e-02, 1.366e-03, -5.8206e-05),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US11487083B2/embodiment-3")
lens.surfaces.add(index=0, thickness=INF)
for i, (radius, thickness, glass) in enumerate(ROWS, start=1):
    extra = {}
    if i in ASPHERES:
        conic, *terms = ASPHERES[i]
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
        is_stop=i == STOP,
        **extra,
    )
lens.surfaces.add(index=len(ROWS) + 1)
lens.set_aperture("EPD", EPD)
lens.fields.set_type("angle")
lens.fields.add(y=0)
lens.fields.add(y=HALF_FIELD)
lens.wavelengths.add(WAVELENGTH, is_primary=True)
lens.ray_tracer.set_aiming("robust")


def chief_ray_height(lens):
    try:
        return abs(value(lens.trace_generic(0, 1, 0, 0, WAVELENGTH).y))
    except ValueError:  # no chief ray found
        return np.nan


out = {"f": value(lens.paraxial.f2())}
out["ih"] = chief_ray_height(lens)
print(json.dumps(out))
