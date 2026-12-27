"""US11947079B2/embodiment-1: wide-angle lens, 5 elements, 3.211 mm, f/2.4. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 3.211 / 2.4
HALF_FIELD = 45.0

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.073, None),  # 1: stop
    (2.293, 1.238, (1.5444, 55.82)),
    (24.962, 0.049, None),
    (7.366, 0.21, (1.67, 19.39)),
    (10.765, 0.286, None),  # 5
    (-6.32, 0.23, (1.661, 20.53)),
    (4.585, 0.153, None),
    (1.969, 0.611, (1.5444, 55.82)),
    (-1.557, 0.353, None),
    (-51.469, 0.379, (1.5346, 55.69)),  # 10
    (1.113, 0.5, None),
    (INF, 0.21, (1.5168, 64.17)),
    (INF, 0.301, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    2: (-15.324, 1.0873e-01, 4.4213e-01, -7.5685e+00, 5.766e+01, -2.6474e+02, 7.5113e+02, -1.2849e+03, 1.2139e+03, -4.8652e+02),
    3: (-79.946, -7.8136e-01, 5.7013e+00, -3.9857e+01, 1.6006e+02, -3.8358e+02, 5.7145e+02, -5.2175e+02, 2.6795e+02, -5.9325e+01),
    4: (-23.83, -6.0511e-01, 5.1512e+00, -3.8021e+01, 1.4614e+02, -3.24e+02, 4.4027e+02, -3.6436e+02, 1.6922e+02, -3.3881e+01),
    5: (-64.229, 1.3524e-01, 9.4292e-01, -9.8189e+00, 3.5634e+01, -7.093e+01, 8.5326e+01, -6.2037e+01, 2.5147e+01, -4.3642e+00),
    6: (-7.9198, 6.8086e-02, 5.6166e-01, -3.7637e+00, 1.1775e+01, -2.225e+01, 2.6385e+01, -1.9187e+01, 7.8214e+00, -1.3722e+00),
    7: (-24.775, -2.357e-01, 4.9134e-01, -1.8523e+00, 4.455e+00, -6.3953e+00, 5.6226e+00, -2.9576e+00, 8.4835e-01, -1.011e-01),
    8: (-22.308, 2.5384e-01, -4.6564e-01, 5.3922e-01, -4.1423e-01, 1.8653e-01, -3.7196e-02, -4.7763e-03, 3.6022e-03, -4.622e-04),
    9: (-0.73526, 4.3979e-01, -3.1222e-01, 1.2473e-01, 6.286e-03, -3.8258e-02, 1.9683e-02, -4.678e-03, 5.4438e-04, -2.4993e-05),
    10: (-2.3657, 3.9512e-02, -3.9629e-01, 3.6526e-01, -1.6138e-01, 4.2009e-02, -6.7959e-03, 6.7247e-04, -3.7177e-05, 8.7321e-07),
    11: (-3.1409, -1.6216e-01, 6.5095e-02, -2.2839e-02, 9.0664e-03, -3.2321e-03, 7.823e-04, -1.1494e-04, 9.2047e-06, -3.0658e-07),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US11947079B2/embodiment-1")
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
