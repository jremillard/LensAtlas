"""US10054791B2/example-2: wide-angle lens, 6 elements, 3.35 mm, f/2.27. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 5
EPD = 3.35 / 2.27

ROWS = [  # radius, thickness, (index, Abbe number)
    (46.3783, 1.0112, (1.58313, 59.38)),  # 1
    (3.1881, 2.5131, None),
    (-13.4465, 2.5001, (1.8061, 40.93)),
    (-8.0867, 1.67, None),
    (INF, 0.2499, None),  # 5: stop
    (63.953, 0.8632, (1.92286, 18.9)),
    (15.0562, 1.6101, None),
    (10.5055, 2.0399, (1.8061, 40.93)),
    (-7.6909, 0.1549, None),
    (10.4629, 2.8474, (1.61881, 63.85)),  # 10
    (-4.9605, 0.2699, None),
    (-4.2728, 0.8, (1.92286, 18.9)),
    (-25.9702, 4.302, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    1: (0.0015654, -5.8089014e-05, 1.7351094e-06, 5.0519007e-08, 3.2883104e-10, -4.0227881e-11, -2.2293092e-12),
    2: (-0.01965248, -2.8201766e-04, 2.3925431e-05, -2.6455255e-06, -9.3781604e-07, -2.4352323e-08, 4.7205806e-09),
    3: (3.987405, -2.4589817e-05, -1.4718131e-04, 3.3461694e-05, -2.5125247e-06, -2.1118172e-07, 4.6863149e-08),
    4: (-3.9118623, -1.3639095e-04, 3.5103502e-05, 7.6640931e-06, -2.0643524e-06, -1.5804988e-08, 7.0019599e-08),
    8: (-3.3378548, 3.4548187e-04, -9.7186039e-05, -3.0722073e-06, -1.7446341e-06, 3.2937745e-07, -5.3243745e-08),
    9: (-1.065770611, -1.0411375e-04, -5.3459088e-05, 1.0501901e-07, -8.1956928e-07, -3.2259681e-08, -1.3452632e-09),
    10: (-0.59058586, -4.2403539e-05, -4.4562616e-06, 7.9299463e-07, 3.3983273e-08, 4.1915724e-08, -7.9359766e-09),
    11: (-0.02930078, 1.7967529e-05, 1.3278971e-05, 6.4335672e-07, -4.4569123e-08, 2.3208298e-08, -7.7610359e-09),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US10054791B2/example-2")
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


def paraxial_focus(lens):
    """Distance from the last surface of the table, for light parallel to the axis."""
    y, u = lens.paraxial.marginal_ray()
    return -value(y[-2]) / value(u[-2])


out = {"f": value(lens.paraxial.f2())}
out["bf"] = paraxial_focus(lens)
print(json.dumps(out))
