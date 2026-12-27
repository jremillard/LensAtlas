"""US9759890B2/embodiment-1: miniature camera lens, 5 elements, 3.421 mm, f/2.05. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 3.421 / 2.05
HALF_FIELD = 41.5

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.25, None),  # 1: stop
    (1.42086, 0.552, (1.5441, 56.12)),
    (114.06203, 0.066, None),
    (-5.28186, 0.225, (1.651, 21.51)),
    (15.69255, 0.255, None),  # 5
    (11.40793, 0.235, (1.651, 21.51)),
    (11.54192, 0.417, None),
    (-4.80314, 0.657, (1.5441, 56.12)),
    (-1.11946, 0.467, None),
    (-2.58104, 0.272, (1.5441, 56.12)),  # 10
    (1.95912, 0.4, None),
    (INF, 0.21, (1.5168, 64.17)),
    (INF, 0.341, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (0.068146, -1.1921e-02, 2.0851e-02, -8.5269e-02, 2.1275e-02, 3.49e-02, 2.2141e-02, -1.2501e-01),
    3: (0.0, -2.281e-02, -1.3024e-02, 8.8008e-02, -1.3505e-01, -1.2073e-01, 6.2492e-03, 8.2286e-02),
    4: (0.0, 6.8314e-02, 5.6668e-02, 7.9184e-03, -4.0275e-02, -8.4171e-02, -7.0973e-02, 1.4224e-01),
    5: (-387.93, 7.2878e-02, 2.2776e-02, -3.4173e-02, 7.7336e-02, -8.7613e-02, -4.8772e-02, 7.1592e-02),
    6: (-253.53, -2.4977e-01, -3.5405e-02, -1.0712e-01, 1.9118e-02, 2.5398e-01, 2.4167e-01, -2.6535e-01),
    7: (116.37, -1.9958e-01, -4.839e-02, 1.5556e-02, 4.3468e-02, 3.8021e-02, 3.975e-02, 3.2725e-02),
    8: (7.7631, -7.1962e-04, -1.4944e-02, -3.2077e-02, 6.2996e-03, 4.3361e-03, 1.002e-03, -6.6594e-04),
    9: (-3.8572, -7.6404e-02, 8.078e-02, -3.643e-02, 7.5631e-03, -3.3522e-04, 4.0454e-04, -2.3129e-04),
    10: (-3.0986, -4.521e-02, 1.2481e-02, 7.2775e-04, -2.3569e-04, -8.7006e-06, -6.1753e-08, 1.3877e-06),
    11: (-16.962, -5.9473e-02, 1.8896e-02, -4.2178e-03, 5.1014e-04, -3.202e-05, -4.9603e-07, 2.9298e-07),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8, 5: 10}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle=0.0, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US9759890B2/embodiment-1")
    lens.surfaces.add(index=0, thickness=INF)
    for i, (radius, thickness, glass) in enumerate(table, start=1):
        extra = {}
        number = first + i - 1  # in the lens
        if number in ASPHERES:
            conic, *terms = ASPHERES[number]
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
            is_stop=i == stop,
            **extra,
        )
    lens.surfaces.add(index=len(table) + 1)
    lens.set_aperture("EPD", epd)
    lens.fields.set_type("angle")
    lens.fields.add(y=0)
    lens.fields.add(y=angle)
    lens.wavelengths.add(WAVELENGTH, is_primary=True)
    return lens


def chief_ray_height(lens):
    lens.ray_tracer.set_aiming("robust")
    try:
        return abs(value(lens.trace_generic(0, 1, 0, 0, WAVELENGTH).y))
    except ValueError:  # no chief ray found
        return np.nan


lens = build(ROWS, EPD, HALF_FIELD)
out = {"f": value(lens.paraxial.f2())}
out["ih"] = chief_ray_height(lens)
for number, front in ELEMENTS.items():
    radius, thickness, _ = ROWS[front]  # the rear surface, with air behind it
    pair = [ROWS[front - 1], (radius, thickness, None)]
    out[f"f_element{number}"] = value(build(pair, 0.1, first=front, stop=1).paraxial.f2())
print(json.dumps(out))
