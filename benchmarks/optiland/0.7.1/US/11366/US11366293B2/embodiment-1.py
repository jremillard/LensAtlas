"""US11366293B2/embodiment-1: wide-angle lens, 4 elements, 1.049 mm, f/2.2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 1.049 / 2.2
HALF_FIELD = 51.2

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.429, None),  # 1: stop
    (2.942, 0.223, (1.6153, 25.94)),
    (0.898, 0.219, None),
    (6.204, 0.904, (1.5444, 55.82)),
    (1.227, 0.072, None),  # 5
    (0.463, 0.952, (1.5444, 55.82)),
    (-0.606, 0.172, None),
    (-0.308, 0.298, (1.67, 19.39)),
    (-0.489, 0.191, None),
    (INF, 0.21, (1.5168, 64.17)),  # 10
    (INF, 0.379, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    2: (13.463, 1.6614e+00, -6.197e+00, 3.8458e+01, -1.8366e+02, 5.946e+02, -9.9973e+02, 6.0367e+02, -4.6717e+01, 6.5264e+02),
    3: (4.463, 2.4259e+00, -2.4024e+01, 1.025e+03, -2.4528e+04, 3.1392e+05, -2.0956e+06, 6.0667e+06, 1.4377e+06, -3.2156e+07),
    4: (-167.14, 2.1874e-01, 5.7987e+00, -1.0237e+02, 1.2639e+03, -9.3186e+03, 2.3028e+04, -3.0467e+03, 1.1048e+06, 1.934e+07),
    5: (-95.748, -3.1332e+00, 1.1688e+01, -4.1794e+01, 9.9136e+01, -1.3206e+02, 7.0335e+01, 6.3024e+00, 4.0469e+00, 8.4498e+00),
    6: (-6.2768, 5.8158e-02, -8.1868e-01, 3.3175e+00, -1.0898e+01, 2.0808e+01, -1.949e+01, 6.4154e+00, 1.2094e-02, 3.8235e-01),
    7: (-1.1497, 1.4686e+00, -4.2281e+00, 1.1008e+01, -2.7988e+01, 4.6604e+01, -4.0885e+01, 1.4449e+01, -1.3932e-02, -5.2195e-02),
    8: (-2.0876, -1.1647e+00, 1.0324e+01, -3.5015e+01, 6.5347e+01, -7.2213e+01, 4.3972e+01, -1.1184e+01, 3.6173e-02, 5.998e-02),
    9: (-3.6064, -1.2976e+00, 6.8932e+00, -1.2875e+01, 1.2599e+01, -6.8734e+00, 1.9542e+00, -2.1381e-01, 1.5127e-03, -1.2645e-03),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US11366293B2/embodiment-1")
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
