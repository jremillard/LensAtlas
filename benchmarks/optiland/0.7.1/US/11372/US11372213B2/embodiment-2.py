"""US11372213B2/embodiment-2: miniature camera lens, 5 elements, 3.172 mm, f/2.2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 3.172 / 2.2
HALF_FIELD = 37.9995

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.098, None),  # 1: stop
    (1.473, 0.464, (1.5439, 55.95)),
    (8.436, 0.042, None),
    (4.642, 0.241, (1.651, 21.49)),
    (2.749, 0.302, None),  # 5
    (3.986, 0.325, (1.651, 21.49)),
    (2.462, 0.143, None),
    (-6.655, 0.792, (1.5439, 55.95)),
    (-0.921, 0.278, None),
    (11.158, 0.405, (1.5352, 56.12)),  # 10
    (0.934, 0.43, None),
    (INF, 0.21, (1.5168, 64.17)),
    (INF, 0.405, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-0.0806999, -1.18139e-02, -5.12626e-02, -7.45325e-01, 2.83689e+00, -4.57885e+00, 1.77612e+00, 9.6521e-01),
    3: (-86.3849, -5.84986e-01, 1.27161e+00, 1.65782e+00, -1.30477e+01, 1.9998e+01, -1.03933e+01, 8.90177e-01),
    4: (12.3834, -6.4679e-01, 1.72407e+00, 2.62777e+00, -1.74132e+01, 2.57302e+01, -1.15974e+01, -8.28581e-01),
    5: (2.67483, -2.84846e-01, 5.13854e-01, 3.66216e+00, -1.45646e+01, 2.1231e+01, -1.12087e+01, 2.51782e-01),
    6: (0.999699, -5.24335e-01, 4.16128e-01, -1.73417e+00, 8.44124e+00, -2.02801e+01, 2.43445e+01, -1.13781e+01),
    7: (4.30932, -3.63329e-01, -1.63441e-01, 8.70858e-01, -1.14236e+00, 4.07316e-01, 4.13502e-01, -3.16156e-01),
    8: (12.7695, 1.28999e-01, -5.43216e-01, 1.09455e+00, -1.13765e+00, 6.38138e-01, -1.39899e-01, -1.08097e-02),
    9: (-4.89947, -3.27037e-01, 5.17749e-01, -7.89793e-01, 9.59046e-01, -7.19521e-01, 3.11842e-01, -5.8537e-02),
    10: (-35.8273, -3.3136e-01, 6.19761e-02, 1.8879e-01, -2.23255e-01, 1.01876e-01, -1.70225e-02, 2.59219e-04),
    11: (-5.08263, -2.31991e-01, 1.7447e-01, -9.31793e-02, 3.12317e-02, -6.37504e-03, 7.18275e-04, -3.39039e-05),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8, 5: 10}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle=0.0, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US11372213B2/embodiment-2")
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
