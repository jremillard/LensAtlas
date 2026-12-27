"""US9304297B2/example-3: miniature camera lens, 6 elements, 2.88 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 3
EPD = 2.88 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius, thickness, (index, Abbe number)
    (-2.50055, 0.331, (1.53385, 53.84)),  # 1
    (-4.14693, 0.07, None),
    (INF, 0.0, None),  # 3: stop
    (2.58396, 0.787, (1.53385, 53.84)),
    (-1.11572, 0.089, None),  # 5
    (-1.95449, 0.42, (1.63351, 23.63)),
    (-24.44208, 0.52, None),
    (-1.03995, 0.726, (1.53385, 53.84)),
    (-0.85719, 0.07, None),
    (3.09971, 0.459, (1.63351, 23.63)),  # 10
    (1.42654, 0.226, None),
    (1.78419, 0.461, (1.53385, 53.84)),
    (1.57941, 0.4, None),
    (INF, 0.145, (1.51633, 64.14)),
    (INF, 0.358, None),  # 15
]

ASPHERES = {  # surface: K, A3, A4, ... A10
    1: (0.00000990000000001, 6.7213567e-03, 1.0166439e-03, -4.8126682e-03, -9.0380484e-03, -9.6200421e-03, 6.7875553e-03, 4.3098383e-02, -1.6143061e-02),
    2: (-2.0000021, -1.1365588e-03, 6.8121856e-03, 2.3773362e-02, 1.1926176e-02, -1.294048e-01, -1.7515981e-01, -7.2517081e-02, 7.9405434e-01),
    4: (-23.264889, -1.1396439e-02, 2.6465678e-01, -5.1205546e-01, 4.3177131e-01, -1.2352807e-01, -4.6224772e-01, 6.2187108e-01, -3.1655513e-01),
    5: (-0.17627169, 1.6840234e-01, -4.5336119e-02, 1.2410894e-01, -2.2728276e-01, -1.0581107e-01, 5.3635607e-02, -1.168421e-01, 2.7480723e-01),
    6: (-3.8437876, 2.1002534e-01, -1.973928e-01, 9.0603548e-02, -3.2184709e-01, -1.3950179e-01, 2.6315605e-01, -2.0862892e-02, 1.1631384e-01),
    7: (-10.3856615, 6.4736154e-02, -1.1312023e-01, 4.2458113e-01, -9.9582357e-01, 8.6614684e-01, -2.4433775e-01, -2.5635384e-02, 6.7489582e-03),
    8: (-0.78354142, -2.1923833e-01, 1.1058218e+00, -3.1288534e+00, 5.0968442e+00, -4.205631e+00, 1.2422729e+00, 4.5820605e-01, -2.8839127e-01),
    9: (-0.86220553, -1.3562726e-01, 7.7650503e-01, -1.7699124e+00, 1.9876853e+00, -9.7821916e-01, -6.9741869e-02, 2.7021327e-01, -6.3597833e-02),
    10: (-1.98584835, -5.7386704e-02, -3.94861e-02, -1.7851194e-02, -2.9404065e-03, 4.609198e-04, 6.1137753e-04, 1.4169785e-05, -8.7699239e-04),
    11: (-0.86122199, -1.9213945e-01, -7.2642457e-03, 9.3408978e-04, -1.8242681e-03, -7.2067221e-04, -3.0483676e-04, 1.0178395e-04, 2.5052379e-04),
    12: (-1.28183201, 4.617276e-02, -5.3640816e-01, 4.7134414e-01, -1.3919163e-01, -4.0829958e-02, 4.2466092e-02, -1.1312178e-02, 1.0288691e-03),
    13: (-10.1163041, 8.0008976e-02, -2.2966178e-01, 1.2167515e-01, 2.965014e-02, -6.0358549e-02, 2.7534642e-02, -5.611623e-03, 4.2827612e-04),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US9304297B2/example-3")
lens.surfaces.add(index=0, thickness=INF)
for i, (radius, thickness, glass) in enumerate(ROWS, start=1):
    extra = {}
    if i in ASPHERES:
        conic, *terms = ASPHERES[i]
        extra = {
            "surface_type": "odd_asphere",
            "conic": conic,
            "coefficients": [0.0, 0.0, *terms],  # starts with r^1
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
# From surface 13, the last one with power, with the plates as thickness / index.
out["bf"] = paraxial_focus(lens) + (
    sum(t / (glass[0] if glass else 1) for _, t, glass in ROWS[12:-1])
)
print(json.dumps(out))
