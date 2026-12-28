"""US7068440B1/example-2: camera lens, 13 elements, 7.92 mm, f/2.8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 14
EPD = 7.92 / 2.8

ROWS = [  # radius, thickness, (index, Abbe number)
    (38.841, 1.2, (1.84666, 23.78)),  # 1
    (20.838, 4.355, None),
    (INF, 15.445, (1.84666, 23.78)),
    (INF, 0.1, None),
    (50.752, 2.41, (1.497, 81.61)),  # 5
    (-53.687, 0.1, None),
    (22.01, 2.548, (1.497, 81.61)),
    (-126.047, 1.029, None),
    (-77.552, 0.8, (1.8061, 40.72)),
    (9.329, 2.898, None),  # 10
    (-13.208, 0.8, (1.72916, 54.67)),
    (10.389, 2.28, (1.84666, 23.78)),
    (-36.359, 14.294, None),
    (INF, 0.1, None),  # 14: stop
    (19.62, 1.586, (1.6935, 53.34)),  # 15
    (-65.325, 0.1, None),
    (INF, 8.509, None),
    (INF, 1.279, None),
    (-33.561, 1.884, (1.48749, 70.44)),
    (-8.781, 0.8, (1.84666, 23.78)),  # 20
    (-19.545, 14.255, None),
    (31.181, 3.551, (1.63854, 55.45)),
    (-25.439, 0.1, None),
    (15.532, 4.334, (1.48749, 70.44)),
    (-19.181, 9.816, (1.83481, 42.72)),  # 25
    (12.295, 1.0, None),
    (10.049, 2.422, (1.62017, 24.01)),
    (18.823, 1.386, None),
    (INF, 1.5, (1.5168, 64.2)),
    (INF, 0.5, None),  # 30
    (INF, 0.5, (1.5168, 64.2)),
    (INF, 1.002, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    10: (0.0, -3.0504146e-05, -8.710954e-07, 6.1640122e-08, -8.1344166e-10, 0.0),
    16: (0.0, 9.5693369e-06, 3.8981932e-07, 9.7560606e-09, -3.4077716e-09, 1.1688253e-10),
    27: (0.0, -1.6102072e-04, -3.8127423e-06, 1.9142668e-08, -1.549014e-08, 1.3511561e-10),
    28: (0.0, -1.212619e-04, 1.2411844e-06, -6.6858332e-07, -1.0013489e-08, 3.7722472e-10),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US7068440B1/example-2")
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
