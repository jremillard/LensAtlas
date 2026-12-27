"""US9632289B2/example-1: camera lens, 14 elements, 51.52 mm, f/2.88. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 13
EPD = 51.52 / 2.88

ROWS = [  # radius, thickness, (index, Abbe number)
    (794.4933, 1.26, (1.84666, 23.78)),  # 1
    (26.042, 4.85, (1.59522, 67.74)),
    (-60.5422, 0.1, None),
    (23.5562, 3.95, (1.7433, 49.33)),
    (-500.9101, 1.6, None),  # 5
    (-105.5377, 1.1, (1.73077, 40.5)),
    (19.2398, 2.56, None),
    (-46.3896, 1.01, (1.5168, 64.2)),
    (23.645, 2.32, (1.84666, 23.78)),
    (64.7859, 9.1, None),  # 10
    (67.7469, 2.95, (1.92286, 20.88)),
    (-67.7469, 2.67, None),
    (INF, 12.68, None),  # 13: stop
    (-32.323, 1.02, (1.74077, 27.79)),
    (32.323, 4.55, (1.59522, 67.74)),  # 15
    (-27.4119, 0.11, None),
    (74.8635, 2.92, (1.618, 63.33)),
    (-74.8635, 1.52, None),
    (37.2563, 3.07, (1.72916, 54.68)),
    (-674.5448, 1.85, None),  # 20
    (-126.2001, 1.01, (1.69895, 30.13)),
    (25.3759, 2.75, None),
    (-47.2254, 1.33, (1.51742, 52.43)),
    (INF, 1.48, None),
    (297.4201, 2.58, (1.67003, 47.23)),  # 25
    (-68.6822, 1.0, None),
    (INF, 1.22, (1.5168, 64.2)),
    (INF, 22.81, None),
]

ASPHERES = {  # surface: K, A3, A4, ... A15
    4: (0.0, -1.9975218e-05, 6.2378398e-07, -6.7539764e-07, -1.4423201e-08, 7.9012377e-10, 1.3838857e-10, 2.1167277e-11, 4.3025158e-13, -1.6841831e-14, -2.1109002e-14, -2.4650413e-15, -5.8476062e-17, 2.9617348e-17),
    6: (0.0, 0.0, 4.1237569e-05, 0.0, -5.6417743e-07, 0.0, 3.6088348e-09, 0.0, -8.8306165e-12, 0.0, 0.0, 0.0, 0.0, 0.0),
    7: (0.0, -1.7101547e-05, 3.8413905e-05, -6.373894e-07, -2.2519977e-07, -2.8870262e-08, -1.5872068e-09, 8.7049597e-11, 4.6685223e-11, 5.4433814e-12, -1.0209216e-13, -5.536815e-14, -1.2829288e-14, 1.29655e-15),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US9632289B2/example-1")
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
