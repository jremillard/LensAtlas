"""US11391921B2/embodiment-3: miniature camera lens, 6 elements, 4.351 mm, f/2.33. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 4.351 / 2.33
HALF_FIELD = 36.82

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.15, None),  # 1: stop
    (2.218, 0.593, (1.5445, 55.99)),
    (3.0, 0.34, None),
    (11.496, 0.239, (1.6713, 19.24)),
    (5.287, 0.074, None),  # 5
    (-14.894, 0.248, (1.5445, 55.99)),
    (1.504, 0.031, None),
    (1.52, 0.574, (1.5445, 55.99)),
    (-1.253, 0.03, None),
    (-1.815, 0.355, (1.5445, 55.99)),  # 10
    (-1.065, 0.122, None),
    (2.417, 0.227, (1.5445, 55.99)),
    (0.748, 2.66, None),
    (INF, 0.21, (1.5168, 64.17)),
    (INF, 0.1, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    2: (0.029759, -8.6321e-05, -1.3436e-01, 4.0466e-01, -1.4504e-01, -1.4963e+00, 2.8737e+00, -1.7647e+00, -4.6717e-02, 2.8861e-01),
    3: (8.7335, -8.1525e-02, -1.5352e-01, 6.431e-01, -1.0139e+00, -1.0921e+00, 4.2255e+00, -3.4351e+00, 1.8363e-01, 4.637e-01),
    4: (-0.28229, -2.8409e-01, 1.3299e-01, -1.6926e-01, 3.2356e-02, 1.2155e-01, 9.1672e-02, -2.1186e-01, 0.0, 0.0),
    5: (18.213, -1.8367e-01, -2.1466e-02, 4.2e-02, 3.8055e-03, 1.0903e-04, -2.5053e-03, -9.4042e-03, 0.0, 0.0),
    6: (82.344, 1.4466e-03, -4.7853e-03, -1.7199e-03, 4.5251e-03, -1.5659e-03, 8.6637e-05, 9.3228e-04, 0.0, 0.0),
    7: (-20.231, -1.5215e-01, 1.4375e-02, 3.8297e-03, -1.0811e-02, -4.6929e-03, -6.6058e-04, 4.9564e-03, 0.0, 0.0),
    8: (-16.698, -2.5374e-02, 1.3762e-02, 6.0978e-04, -2.6129e-03, -9.4133e-04, 7.0033e-04, -3.695e-04, -3.4217e-05, -1.7276e-06),
    9: (-13.225, -2.4537e-03, 2.7962e-02, 2.1863e-03, -7.5218e-04, 7.0104e-05, -1.0739e-04, -2.7566e-04, 3.0821e-06, -9.8778e-07),
    10: (-28.261, 8.4994e-03, -1.3257e-02, 4.4148e-03, 3.5012e-03, 1.8047e-03, -4.4056e-04, -4.038e-04, 2.1256e-06, 5.4981e-06),
    11: (-6.519, -1.1243e-02, 4.5553e-02, -6.1577e-03, -1.2918e-03, -4.9127e-04, 3.8261e-05, 2.7456e-05, -1.4155e-07, -1.8509e-07),
    12: (-6.4055, -4.2215e-02, 6.9398e-03, 4.8943e-04, 1.4792e-04, -1.4992e-05, -1.497e-05, 1.1229e-06, 1.3202e-07, -2.2483e-10),
    13: (-4.3413, -3.256e-02, 7.0694e-03, -8.1639e-04, 8.3619e-06, 2.4062e-05, 3.405e-06, -9.7568e-07, -3.5476e-08, 1.1424e-09),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US11391921B2/embodiment-3")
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
