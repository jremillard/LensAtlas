"""US9638889B2/embodiment-3: miniature camera lens, 6 elements, 1.068 mm, f/2.8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 7
EPD = 1.068 / 2.8

ROWS = [  # radius, thickness, (index, Abbe number)
    (17.597, 1.502, (1.583, 59.4)),  # 1
    (3.821, 2.098, None),
    (-9.106, 1.023, (1.535, 55.7)),
    (1.212, 0.329, None),
    (1.818, 1.462, (1.636, 23.9)),  # 5
    (-6.979, 0.469, None),
    (INF, 0.499, None),  # 7: stop
    (2.595, 0.747, (1.535, 55.7)),
    (1.503, 0.254, None),
    (1.314, 0.827, (1.535, 55.7)),  # 10
    (-1.107, 0.251, None),
    (9.07, 0.361, (1.535, 55.7)),
    (1.605, 0.255, None),
    (INF, 0.3, (1.517, 64.2)),
    (INF, 0.529, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    3: (-19.819, 4.6415e-05, -1.3334e-04, -3.8455e-06, 4.0195e-06, -2.1427e-07),
    4: (-0.53335, -5.9861e-02, -2.2449e-02, 1.1656e-03, 1.1429e-03, -4.0696e-04),
    5: (-0.033057, -1.3981e-02, -1.2778e-02, -2.2626e-03, 1.0448e-03, -1.7308e-04),
    6: (-19.042, 6.9144e-02, -9.8242e-02, 1.2128e-01, -7.6861e-02, 1.8096e-02),
    8: (-33.306, 3.0698e-02, -7.9512e-03, -8.5601e-03, 1.7832e-03, -6.2233e-05),
    9: (-75.252, -1.2509e-01, -1.9026e-02, -8.5583e-03, 9.8157e-04, -6.2233e-05),
    10: (-31.995, -7.5992e-02, -1.3853e-02, -1.836e-02, -5.1216e-03, -6.2233e-05),
    11: (-1.5256, 2.5146e-02, 6.1938e-03, 2.5435e-03, -2.9201e-04, -6.2233e-05),
    12: (9.6844, -2.1231e-02, -6.746e-03, 8.9e-04, -1.8957e-04, 7.8409e-05),
    13: (-1.8379, -1.7094e-01, 4.1269e-02, -2.2677e-03, -5.5572e-04, 6.2233e-05),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US9638889B2/embodiment-3")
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
lens.wavelengths.add(WAVELENGTH, is_primary=True)


out = {"f": value(lens.paraxial.f2())}
print(json.dumps(out))
