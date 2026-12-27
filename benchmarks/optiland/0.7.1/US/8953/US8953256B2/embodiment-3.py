"""US8953256B2/embodiment-3: miniature camera lens, 5 elements, 4.106 mm, f/2.25. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 2
EPD = 4.106 / 2.25
HALF_FIELD = 34.48

ROWS = [  # radius, thickness, (index, Abbe number)
    (1.81, 0.619, (1.5346, 56.16)),  # 1
    (-4.61, 0.094, None),  # 2: stop
    (-2.073, 0.28, (1.6355, 23.91)),
    (-87.461, 0.102, None),
    (1.407, 0.28, (1.6355, 23.91)),  # 5
    (1.608, 0.712, None),
    (-2.47, 0.724, (1.5346, 56.16)),
    (-0.977, 0.079, None),
    (-10.924, 0.681, (1.5094, 55.87)),
    (1.38, 0.3, None),  # 10
    (INF, 0.3, (1.5168, 64.17)),
    (INF, 0.824, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (1.011, -5.775e-02, 2.481e-02, -1.504e-01, 1.673e-01, -1.622e-01, 4.692e-02, 6.525e-03),
    2: (0.0, 2.388e-02, -8.027e-02, 5.72e-02, -6.533e-02, 2.832e-02, 3.545e-02, -2.914e-02),
    3: (0.0, 3.002e-01, -3.518e-01, 3.153e-01, 7.583e-02, -4.523e-01, 4.784e-01, -1.833e-01),
    4: (0.0, -6.536e-03, 1.149e-02, 1.648e-02, -1.86e-02, 7.241e-02, -4.913e-02, -6.77e-03),
    5: (0.0, -3.004e-01, 1.128e-01, -3.398e-01, 4.979e-01, -2.572e-01, 2.945e-02, -2.653e-03),
    6: (0.0, -1.277e-02, -2.647e-01, 2.234e-01, 2.36e-02, -9.692e-02, 3.891e-02, -3.696e-03),
    7: (0.0, 2.645e-02, 3.372e-03, -3.2e-02, 1.373e-01, -1.82e-01, 1.072e-01, -2.646e-02),
    8: (-0.6298, 2.635e-01, -1.899e-01, 1.494e-01, -3.424e-02, 5.082e-04, -2.247e-03, 9.65e-04),
    9: (0.0, -5.716e-02, 9.641e-03, 1.923e-02, -1.11e-02, 2.512e-03, -2.322e-04, 2.152e-06),
    10: (-8.767, -8.868e-02, 4.785e-02, -2.236e-02, 7.197e-03, -1.491e-03, 1.763e-04, -9.007e-06),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 3, 4: 7}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle=0.0, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US8953256B2/embodiment-3")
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
