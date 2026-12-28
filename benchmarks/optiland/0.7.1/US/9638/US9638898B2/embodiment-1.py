"""US9638898B2/embodiment-1: miniature camera lens, 5 elements, 4.109 mm, f/2.2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 4.109 / 2.2
HALF_FIELD = 34.893

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.17, None),  # 1: stop
    (2.1489, 0.645, (1.535, 56.16)),
    (-8.2149, 0.023, None),
    (4.2662, 0.302, (1.614, 25.577)),
    (1.6236, 0.4023, None),  # 5
    (4.5097, 0.4861, (1.535, 56.16)),
    (21.1852, 0.5365, None),
    (3.9426, 0.6314, (1.535, 56.16)),
    (1.9422, 0.2267, None),
    (0.9975, 0.5925, (1.535, 56.16)),  # 10
    (1.0772, 0.35, None),
    (INF, 0.3, (1.517, 64.198)),
    (INF, 0.6068, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (0.0, -2.117e-02, -4.623e-03, -8.926e-03, -9.32e-03, 0.0, 0.0, 0.0),
    3: (0.0, 1.812e-02, -7.453e-02, 3.686e-02, -1.23e-02, 0.0, 0.0, 0.0),
    4: (0.0, -5.379e-02, 9.387e-03, -1.272e-02, 1.637e-02, 0.0, 0.0, 0.0),
    5: (0.0, -1.095e-01, 7.311e-02, -6.365e-02, 2.498e-02, 0.0, 0.0, 0.0),
    6: (0.0, -2.784e-02, 1.933e-02, -7.745e-03, -3.34e-03, 2.097e-03, 3.267e-03, -1.046e-03),
    7: (0.0, -3.851e-02, -2.759e-02, 2.542e-02, -2.442e-04, -6.72e-03, 1.522e-03, 1.236e-03),
    8: (0.0, 1.232e-02, -7.016e-02, 3.997e-02, -2.197e-02, 4.515e-03, 0.0, 0.0),
    9: (-36.49, 3.099e-02, -1.798e-02, 4.675e-04, -2.736e-04, 0.0, 0.0, 0.0),
    10: (-5.604, -9.334e-02, -4.533e-03, 1.187e-02, -6.781e-04, -6.982e-04, -1.354e-04, 5.108e-05),
    11: (-4.108, -8.296e-02, 1.695e-02, -2.682e-03, 3.04e-04, -1.981e-05, -5.846e-06, 9.419e-07),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8, 5: 10}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle=0.0, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US9638898B2/embodiment-1")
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
