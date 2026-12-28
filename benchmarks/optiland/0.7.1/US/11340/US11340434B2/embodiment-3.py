"""US11340434B2/embodiment-3: miniature camera lens, 6 elements, 3.041 mm, f/1.92. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 3.041 / 1.92
HALF_FIELD = 42.5

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, 0.069, None),  # 1: stop
    (-3.092, 0.208, (1.6781, 19.39)),
    (-2.617, 0.07, None),
    (-6.11, 0.242, (1.6682, 20.4)),
    (25.862, 0.019, None),  # 5
    (5.815, 0.429, (1.5462, 55.95)),
    (5.664, 0.048, None),
    (-18.54, 0.148, (1.6682, 20.4)),
    (8.567, 0.129, None),
    (4.122, 0.678, (1.5462, 55.95)),  # 10
    (-1.6, 1.548, None),
    (1.894, 0.299, (1.5142, 56.26)),
    (1.835, 0.35, None),
    (INF, 0.21, (1.5168, 64.17)),
    (INF, 1.165, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-11.173, 6.876562e-03, 2.00936847e-01, -1.07592115e-01, 1.45085359e-01, -3.68947362e-01, 4.3553088e-01, -1.6415794e-01),
    3: (-7.0576, 8.089635e-03, 3.80815621e-01, -4.4173222e-01, 4.63598589e-01, -1.85871443e-01, -2.9741555e-01, 3.74299376e-01),
    4: (-14514000000000000000.0, -1.29090765e-01, 1.33268046e-01, -3.57387306e-01, 1.40414918e-01, 1.25564392e-01, -2.50700929e-01, 1.17834373e-01),
    5: (229.35, -1.70683482e-01, 2.14235774e-01, -8.98592944e-01, 1.605845562e+00, -1.764560475e+00, 1.218924615e+00, -4.03382181e-01),
    6: (-405.54, 4.0856022e-02, -2.07040081e-01, 3.74245134e-01, -8.71508284e-01, 1.525555279e+00, -1.392172124e+00, 4.95497046e-01),
    7: (-1138600000000000.0, -3.17426684e-01, -1.47837814e-01, 1.24650283e+00, -2.464720555e+00, 2.440640555e+00, -1.332747849e+00, 3.57912925e-01),
    8: (-6481.9, -4.24278833e-01, 1.9685003e-01, 6.3997848e-02, 5.89161321e-01, -1.849432987e+00, 1.776884906e+00, -5.53918647e-01),
    9: (44.15, -2.13194247e-01, -8.0317902e-02, 4.0808355e-01, -4.50209595e-01, 2.44480092e-01, -4.7367722e-02, -2.577152e-03),
    10: (-969690000000000.0, -8.8717693e-02, -6.6722749e-02, -6.811299e-02, 2.79329714e-01, -2.4383126e-01, 1.02475856e-01, -1.8041337e-02),
    11: (-0.7554, -2.9271866e-02, 4.058558e-02, -1.13351473e-01, 1.20767371e-01, -6.5734708e-02, 1.7852062e-02, -1.810732e-03),
    12: (-10532000000000000.0, -3.08390766e-01, 1.38784616e-01, -2.572178e-02, -1.9890103e-02, 8.3e-03, 8.94e-04, -8.04e-04),
    13: (-8.6112, -1.62213653e-01, 1.08573528e-01, -4.8508757e-02, 1.3902703e-02, -2.45e-03, 2.4e-04, -1e-05),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US11340434B2/embodiment-3")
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
