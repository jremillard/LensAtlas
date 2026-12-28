"""US7751128B2/example-3: wide-angle lens, 3 elements, 2.43 mm, f/2.8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 5
EPD = 2.43 / 2.8
HALF_FIELD = 47.43

ROWS = [  # radius, thickness, (index, Abbe number)
    (-15.444, 0.9, (1.56384, 60.31)),  # 1
    (6.251, 2.09, None),
    (-13.3, 1.4, (1.5834, 30.23)),
    (-3.534, 2.06, None),
    (INF, 0.68, None),  # 5: stop
    (-6.766, 1.25, (1.53048, 55.72)),
    (-1.553, 1.5, None),
    (INF, 0.3, (1.5168, 64.17)),
    (INF, 1.57, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (0.0, 1.57268613424e-03, 8.91094241168e-04, -7.22002307298e-05, 3.05229156678e-06),
    4: (0.0, 9.25630859075e-03, 6.46259022957e-04, -9.72484623323e-05, 6.69418858731e-06),
    6: (0.0, -5.42254845905e-02, -2.40496924714e-02, 3.08012988227e-02, -1.55448648985e-02),
    7: (0.0, 1.13237005971e-02, 6.54263204829e-04, -3.05257360566e-03, 3.17108372734e-03),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US7751128B2/example-3")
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
