"""US10678020B2/example-1: miniature camera lens, 5 elements, 4.95 mm, f/2.3. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 5
EPD = 4.95 / 2.3
HALF_FIELD = 18.0

ROWS = [  # radius, thickness, (index, Abbe number)
    (1.7802, 0.9461, (1.544, 55.86)),  # 1
    (-4.4378, 0.04, None),
    (132.2669, 0.207, (1.661, 20.37)),
    (3.6, 0.217, None),
    (INF, 0.3037, (1.535, 55.66)),  # 5: stop
    (INF, 0.8258, None),
    (-3.0491, 0.2, (1.544, 55.86)),
    (-25.4216, 0.3156, None),
    (18.6788, 0.4452, (1.661, 20.37)),
    (-10.7156, 0.0861, None),  # 10
    (-5.4059, 0.3444, (1.535, 55.66)),
    (10.4162, 0.0101, None),
    (INF, 0.21, (1.517, 64.17)),
    (INF, 0.7883, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (-1.660269, 2.469511e-02, -2.04879e-03, -5.223881e-03, 6.233252e-03, -3.1547e-03, 6.571396e-04, 2.701078e-05),
    2: (-11.91489, 4.071218e-02, 2.749852e-02, -5.184218e-02, 2.015429e-02, 1.451411e-02, -1.343663e-02, 3.178197e-03),
    3: (0.0, 4.83322e-02, 9.043305e-02, -3.324224e-02, -1.853423e-01, 2.348367e-01, -9.39311e-02, 1.003331e-02),
    4: (-3.259898, 7.758519e-02, 1.14977e-01, 8.029382e-02, -2.760855e-01, -8.066624e-02, 3.979531e-01, -1.645744e-01),
    5: (0.0, 1.213871e-01, 7.901393e-02, -6.251477e-04, -1.546872e-01, 6.81954e-02, 0.0, 0.0),
    6: (0.0, 7.591957e-03, 3.698995e-02, -9.985825e-02, 2.330313e-02, -3.67421e-02, 0.0, 0.0),
    7: (8.641597, -2.237762e-01, 5.053168e-01, -2.231782e-01, -3.813308e-01, 1.329591e-01, 0.0, 0.0),
    8: (98.99756, -2.77863e-01, 5.307494e-01, 9.895047e-02, -6.893191e-01, 3.538492e-01, 0.0, 0.0),
    9: (0.0, -1.589417e-01, -3.055324e-01, 7.985743e-01, -9.772045e-01, 6.158385e-01, -1.462924e-01, 0.0),
    10: (71.14994, -7.262471e-02, -2.569834e-01, 4.225867e-01, -3.151506e-01, 1.230874e-01, -1.780764e-02, 0.0),
    11: (8.042867, -2.368421e-01, 3.005668e-01, -1.447787e-01, 4.210511e-02, -8.184242e-03, 0.0, 0.0),
    12: (45.66465, -2.547951e-01, 3.010466e-01, -2.104653e-01, 7.707323e-02, -1.245526e-02, 0.0, 0.0),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US10678020B2/example-1")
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


def paraxial_focus(lens):
    """Distance from the last surface of the table, for light parallel to the axis."""
    y, u = lens.paraxial.marginal_ray()
    return -value(y[-2]) / value(u[-2])


def chief_ray_height(lens):
    try:
        return abs(value(lens.trace_generic(0, 1, 0, 0, WAVELENGTH).y))
    except ValueError:  # no chief ray found
        return np.nan


out = {"f": value(lens.paraxial.f2())}
# From surface 12, the last one with power, with the plates as thickness / index.
out["bf"] = paraxial_focus(lens) + (
    sum(t / (glass[0] if glass else 1) for _, t, glass in ROWS[11:-1])
)
out["ih"] = chief_ray_height(lens)
print(json.dumps(out))
