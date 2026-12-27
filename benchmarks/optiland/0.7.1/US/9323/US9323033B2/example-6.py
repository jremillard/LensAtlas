"""US9323033B2/example-6: camera lens, 18 elements, 1 mm, f/1.96. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 15
EPD = 1 / 1.96

ROWS = [  # radius, thickness, (index, Abbe number)
    (46.6533, 0.43, (1.80518, 25.42)),  # 1
    (12.707, 1.79, (1.497, 81.54)),
    (-61.8851, 0.02, None),
    (15.5377, 1.0, (1.497, 81.54)),
    (172.2196, 0.02, None),  # 5
    (8.4167, 0.99, (1.804, 46.58)),
    (20.8615, 0.22, None),
    (16.7927, 0.19, (2.001, 29.13)),
    (1.9101, 0.79, None),
    (-9.142, 0.18, (2.001, 29.13)),  # 10
    (7.1243, 0.16, None),
    (3.7179, 1.17, (1.80809, 22.76)),
    (-2.2616, 0.18, (1.883, 40.76)),
    (30.7448, 8.11, None),
    (INF, 0.89, None),  # 15: stop
    (8.4219, 0.67, (1.80809, 22.76)),
    (-3.7026, 0.16, (1.91082, 35.25)),
    (116.8565, 0.64, None),
    (-5.2669, 0.16, (1.6398, 34.47)),
    (-14.7788, 0.12, None),  # 20
    (8.1884, 0.59, (1.58313, 59.46)),
    (-5.4223, 0.36, None),
    (102.1949, 0.16, (1.95906, 17.47)),
    (7.1814, 2.63, None),
    (7.0589, 0.8, (1.59282, 68.62)),  # 25
    (-4.28, 0.16, (1.95375, 32.32)),
    (-8.7545, 0.09, None),
    (9.3534, 0.51, (1.58313, 59.46)),
    (-8.9692, 0.34, None),
    (-27.8336, 0.16, (2.001, 29.13)),  # 30
    (3.4229, 0.68, (1.8, 29.84)),
    (-11.6626, 0.93, None),
    (INF, 1.3, (1.51633, 64.14)),
    (INF, 4.14, (1.60342, 38.03)),
    (INF, 0.331037, None),  # 35
]

ASPHERES = {  # surface: K, A3, A4, ... A20
    21: (-1.081446274, -3.7414589e-05, 6.9466365e-03, -2.7665709e-02, 2.8001635e-02, 1.8828571e-02, -4.7625939e-02, 7.8475381e-03, 2.603817e-02, -1.0444674e-02, -5.7171109e-03, 2.9564117e-04, 4.8333013e-03, -1.1894426e-03, -1.2789976e-03, -4.890398e-04, 1.4963817e-03, -7.3339792e-04, 1.1513801e-04),
    22: (-3.6259744, -1.6379415e-04, 4.5673982e-03, -1.8911256e-02, 3.2892284e-02, -6.2516488e-02, 1.175828e-01, -1.1576431e-01, 1.3821414e-02, 6.2433525e-02, -4.3165139e-02, 8.0494608e-03, 6.6243254e-04, -2.9766993e-03, 2.4432497e-03, 1.8807987e-03, -3.168072e-03, 1.4165056e-03, -2.1724401e-04),
    28: (-51.786853, 4.4460876e-05, 5.2346044e-03, 4.232106e-03, -7.3091134e-03, 1.1436289e-02, -1.7834948e-02, 8.9752848e-03, 3.4816087e-03, 4.9415646e-06, -4.9839068e-03, -9.4404739e-05, 2.8420702e-03, 1.1211471e-03, -3.2776619e-03, 1.6325578e-03, -1.1574334e-04, -1.2068112e-04, 2.6292862e-05),
    29: (-2.8732401, 4.9815364e-07, -1.6489111e-03, 3.152458e-03, 9.7204921e-04, -3.3195851e-03, -2.5435681e-03, 4.8232902e-03, -1.6394516e-03, 7.7927502e-04, -4.481816e-04, -6.8141096e-04, 2.6211922e-04, 6.019636e-04, -5.5497359e-04, 2.2937687e-04, -7.8494733e-05, 2.3745724e-05, -3.4508759e-06),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US9323033B2/example-6")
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
