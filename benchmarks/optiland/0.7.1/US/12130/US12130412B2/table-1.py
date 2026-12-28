"""US12130412B2/table-1: miniature camera lens, 5 elements, 3.635 mm, f/2.06. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 3.635 / 2.06
HALF_FIELD = 42.0

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.215, None),  # 1: stop
    (1.34, 0.559, (1.5444, 55.82)),
    (4.008, 0.055, None),
    (10.792, 0.235, (1.67, 19.39)),
    (4.648, 0.335, None),  # 5
    (-14.656, 0.3, (1.5444, 55.82)),
    (-23.982, 0.422, None),
    (-24.771, 0.423, (1.5444, 55.82)),
    (-2.108, 0.591, None),
    (3.119, 0.353, (1.5346, 55.69)),  # 10
    (1.023, 0.4, None),
    (INF, 0.11, (1.5168, 64.17)),
    (INF, 0.407, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    2: (-1.3538, 2.0898e-02, 6.6365e-01, -4.7452e+00, 2.1036e+01, -5.8799e+01, 1.0394e+02, -1.1275e+02, 6.8423e+01, -1.7828e+01),
    3: (-25.999, -2.1104e-01, 7.6188e-01, -6.7009e+00, 3.8563e+01, -1.2896e+02, 2.6249e+02, -3.2458e+02, 2.2505e+02, -6.73e+01),
    4: (-182.42, -1.823e-01, 1.5881e-01, -1.4018e+00, 2.0982e+01, -1.0288e+02, 2.6316e+02, -3.8229e+02, 2.9985e+02, -9.8923e+01),
    5: (-4.6393, 8.1136e-02, -1.6118e+00, 1.6136e+01, -7.9321e+01, 2.3813e+02, -4.4166e+02, 4.8356e+02, -2.7624e+02, 5.9024e+01),
    6: (-19.601, -2.7092e-01, 4.6086e-02, -1.1196e+00, 6.3816e+00, -1.7878e+01, 2.2848e+01, -8.24e+00, -9.5415e+00, 8.3345e+00),
    7: (60.103, -3.1732e-01, 9.9173e-01, -6.7749e+00, 2.7503e+01, -6.9835e+01, 1.1102e+02, -1.0739e+02, 5.7604e+01, -1.3029e+01),
    8: (149.25, -3.8576e-02, -1.5875e-01, 4.4738e-01, -9.0457e-01, 1.1762e+00, -9.7091e-01, 4.8247e-01, -1.2913e-01, 1.4183e-02),
    9: (-2.3265, -7.702e-02, 9.2589e-02, -1.529e-01, 2.1601e-01, -1.8169e-01, 9.5865e-02, -3.1789e-02, 6.0177e-03, -4.9036e-04),
    10: (-47.973, -5.4778e-01, 4.358e-01, -2.1952e-01, 8.4102e-02, -2.3653e-02, 4.5432e-03, -5.543e-04, 3.8475e-05, -1.1543e-06),
    11: (-6.5695, -2.4999e-01, 1.9154e-01, -1.0266e-01, 3.7893e-02, -9.5074e-03, 1.5643e-03, -1.5919e-04, 9.0115e-06, -2.1608e-07),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US12130412B2/table-1")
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
