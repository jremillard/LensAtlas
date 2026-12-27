"""US10295799B2/example-13: camera lens, 4 elements, 6.43 mm, f/2.6. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 5
EPD = 6.43 / 2.6

ROWS = [  # radius, thickness, (index, Abbe number)
    (9.3187, 3.0, (2.001, 29.13)),  # 1
    (INF, 0.4, None),
    (-4.8536, 0.8, (1.6336, 23.61)),
    (4.1006, 0.3815, None),
    (INF, 0.45, None),  # 5: stop
    (16.2547, 2.8, (1.53114, 55.44)),
    (-3.5571, 0.2, None),
    (9.2079, 2.0, (1.7725, 49.6)),
    (INF, 0.2, None),
    (INF, 1.0, (1.5168, 64.2)),  # 10
    (INF, 4.7255, None),
]

ASPHERES = {  # surface: K, A3, A4, A5, A6, A7, A8
    3: (-1.0, 2.2741981e-03, 1.3529127e-03, 1.8968717e-03, -2.9727994e-04, -8.6087094e-05, -1.1924552e-05),
    4: (-1.0, 1.9896045e-02, -6.6606611e-02, 1.2421884e-01, -1.1541948e-01, 5.6800325e-02, -1.1180052e-02),
    6: (-1.0, -2.4111549e-02, 8.7255257e-02, -1.7725113e-01, 1.7200482e-01, -8.2735017e-02, 1.5572438e-02),
    7: (-1.0, -1.0681893e-02, 1.8488144e-02, -2.3338267e-02, 1.1533534e-02, -2.6925309e-03, 1.5499083e-04),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US10295799B2/example-13")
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


out = {"f": value(lens.paraxial.f2())}
print(json.dumps(out))
