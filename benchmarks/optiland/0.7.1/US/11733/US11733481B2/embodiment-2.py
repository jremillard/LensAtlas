"""US11733481B2/embodiment-2: miniature camera lens, 5 elements, 9.827 mm, f/2.4. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 9.827 / 2.4
HALF_FIELD = 19.1

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.223, None),  # 1: stop
    (3.145, 1.163, (1.5444, 55.82)),
    (-13.967, 0.782, None),
    (462.746, 0.25, (1.67, 19.39)),
    (4.628, 0.67, None),  # 5
    (58.034, 0.27, (1.5444, 55.82)),
    (15.588, 2.107, None),
    (-18.42, 1.043, (1.67, 19.39)),
    (-7.105, 1.044, None),
    (11.342, 0.842, (1.5444, 55.82)),  # 10
    (3.756, 0.459, None),
    (INF, 0.21, (1.5168, 64.17)),
    (INF, 0.836, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    2: (-0.39866, 9.6104e-04, 7.7893e-05, -8.7816e-05, 8.6184e-05, -5.3312e-05, 2.0083e-05, -4.5196e-06, 5.5587e-07, -2.8914e-08),
    3: (-9.1845, 5.5624e-03, -1.0713e-03, 2.5686e-04, -7.6057e-05, 2.1375e-05, -3.9976e-06, 2.4033e-07, 4.3627e-08, -6.0419e-09),
    4: (99.0, 1.7349e-02, -5.8525e-03, 3.2358e-03, -1.1042e-03, 1.0127e-04, 7.0513e-05, -3.1108e-05, 5.5939e-06, -4.0941e-07),
    5: (4.4668, 8.9506e-03, -2.968e-03, 2.8922e-03, -3.6671e-04, -7.2989e-04, 5.8197e-04, -2.2898e-04, 4.9461e-05, -4.588e-06),
    6: (-99.0, 2.5291e-02, 4.5166e-03, -6.4251e-04, -3.9354e-04, 4.7028e-04, -2.5421e-04, 7.6163e-05, -1.1309e-05, 6.5287e-07),
    7: (35.937, 2.956e-02, 3.3707e-03, -1.4264e-03, 5.1402e-04, -2.2002e-04, 1.1619e-04, -4.4548e-05, 1.0186e-05, -9.0195e-07),
    8: (25.383, -5.0196e-03, 7.6581e-04, -1.0478e-03, 5.5748e-04, -2.4528e-04, 7.4224e-05, -1.4229e-05, 1.5201e-06, -6.6477e-08),
    9: (1.1904, -8.892e-03, 2.683e-03, -1.1782e-03, 3.4678e-04, -8.8516e-05, 1.7587e-05, -2.3935e-06, 1.8878e-07, -6.2035e-09),
    10: (-23.431, -4.0936e-02, 9.3173e-03, -1.4766e-03, 9.2655e-05, 1.4181e-05, -3.4692e-06, 2.4868e-07, -1.6661e-09, -3.7062e-10),
    11: (-5.4313, -3.4496e-02, 9.4268e-03, -2.2256e-03, 4.0227e-04, -5.5043e-05, 5.4734e-06, -3.7044e-07, 1.5111e-08, -2.7769e-10),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US11733481B2/embodiment-2")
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
