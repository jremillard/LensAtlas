"""US12019232B2/table-1: miniature camera lens, 2 elements, 0.385 mm, f/2.76. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
OBJECT_DISTANCE = 10.0
STOP = 1
EPD = 0.385 / 2.76

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, 0.039083, None),  # 1: stop
    (-5.518499, 0.396347, (1.851, 40.1)),
    (-0.360885, 0.017873, None),
    (-0.458848, 0.430578, (1.851, 40.1)),
    (-0.352798, 0.05, None),  # 5
    (INF, 0.21, (1.517, 64.21)),
    (INF, 0.153863, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    2: (49.999098, -4.847456e+00, -5.07172e+02, 1.289472e+04, 1.843671e+05, -1.876634e+07),
    3: (-6.805635, -3.738569e+00, -3.711547e+01, 4.236333e+02, -4.888397e+03, 3.204418e+04),
    4: (-12.25898, 2.78859e-02, -4.45713e+01, 2.147507e+02, 1.74733e+03, -6.953613e+03),
    5: (-2.872556, -1.765773e+00, -4.579382e+00, 1.409523e+02, -9.42151e+02, 2.257683e+03),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US12019232B2/table-1")
lens.surfaces.add(index=0, thickness=OBJECT_DISTANCE)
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
lens.wavelengths.add(WAVELENGTH, is_primary=True)


out = {"f": value(lens.paraxial.f2())}
print(json.dumps(out))
