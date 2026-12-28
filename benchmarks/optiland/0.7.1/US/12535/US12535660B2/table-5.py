"""US12535660B2/table-5: wide-angle lens, 7 elements, 3.706 mm, f/1.9696. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 5
EPD = 3.706 / 1.9696
HALF_FIELD = 57.04

ROWS = [  # radius, thickness, (index, Abbe number)
    (-4.8337, 0.4554, (1.5458, 56)),  # 1
    (30.6701, 0.0449, None),
    (1.4003, 0.354, (1.5458, 56)),
    (1.9027, 0.4947, None),
    (INF, 0.0279, None),  # 5: stop
    (10.7884, 1.1581, (1.5458, 56)),
    (-3.2107, 0.3693, None),
    (-6.8343, 0.3, (1.6769, 19.2)),
    (17.7745, 0.083, None),
    (114.584, 1.1243, (1.5458, 56)),  # 10
    (-1.3546, 0.03, None),
    (1.9509, 0.3, (1.5699, 37.4)),
    (1.1684, 0.8808, None),
    (3.415, 0.4, (1.5458, 56)),
    (1.4868, 0.4066, None),  # 15
    (INF, 0.21, (1.5168, 64.2)),
    (INF, 0.49, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A30
    1: (-60.2046, 8.16e-02, -6.02e-02, 4.13e-02, -2.29e-02, 9.8e-03, -3.1e-03, 7e-04, -1e-04, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    2: (55.3146, 9.32e-02, -1.538e-01, 1.929e-01, -1.954e-01, 1.553e-01, -9.4e-02, 4.28e-02, -1.45e-02, 3.7e-03, -7e-04, 1e-04, 0.0, 0.0, 0.0),
    3: (-3.2942, 9.01e-02, -1.325e-01, 2.984e-01, -6.112e-01, 8.422e-01, -7.711e-01, 4.83e-01, -2.108e-01, 6.45e-02, -1.37e-02, 2e-03, -2e-04, 0.0, 0.0),
    4: (1.5474, 3.8e-03, 9.2e-02, -4.114e-01, 1.2271e+00, -2.762e+00, 4.5465e+00, -5.4285e+00, 4.7685e+00, -3.0819e+00, 1.4366e+00, -4.653e-01, 9.86e-02, -1.22e-02, 7e-04),
    6: (-85.7565, 5.9e-03, -8.2e-03, 1.3e-03, -1.11e-02, 1.3e-03, 6.7e-03, -5e-03, 1.8e-03, -4e-04, 1e-04, 0.0, 0.0, 0.0, 0.0),
    7: (3.5259, -5.43e-02, -7.63e-02, 6.46e-01, -3.4048e+00, 1.1607e+01, -2.72988e+01, 4.5869e+01, -5.59388e+01, 4.9587e+01, -3.1585e+01, 1.40635e+01, -4.1489e+00, 7.275e-01, -5.73e-02),
    8: (12.3795, -1.704e-01, 3.17e-01, -1.997e+00, 7.9264e+00, -2.03864e+01, 3.58266e+01, -4.43994e+01, 3.95288e+01, -2.54321e+01, 1.17306e+01, -3.7816e+00, 8.083e-01, -1.028e-01, 5.9e-03),
    9: (99.0, -1.213e-01, -4.66e-02, 1.526e-01, 4.2e-02, -5.322e-01, 8.929e-01, -8.187e-01, 4.833e-01, -1.939e-01, 5.36e-02, -1.01e-02, 1.2e-03, -1e-04, 0.0),
    10: (99.0, -1.12e-02, -2.053e-01, 6.068e-01, -9.216e-01, 9.057e-01, -6.266e-01, 3.171e-01, -1.191e-01, 3.31e-02, -6.7e-03, 1e-03, -1e-04, 0.0, 0.0),
    11: (-1.1174, 4.14e-02, 5.2e-02, -1.91e-01, 3.053e-01, -3.079e-01, 2.149e-01, -1.074e-01, 3.88e-02, -1e-02, 1.8e-03, -2e-04, 0.0, 0.0, 0.0),
    12: (-19.8893, 3.05e-02, -3.24e-02, 9.3e-03, -2.9e-03, 1.2e-03, -5e-04, 1e-04, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    13: (-6.6924, 4.41e-02, -3.61e-02, 1.08e-02, -1.5e-03, -1e-04, 1e-04, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    14: (-74.7454, -4.35e-02, 1.09e-02, -2.1e-03, 3e-04, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    15: (-8.4635, -1.87e-02, 1e-03, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 3, 3: 6, 4: 8, 5: 10, 6: 12, 7: 14}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle=0.0, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US12535660B2/table-5")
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


def paraxial_focus(lens):
    """Distance from the last surface of the table, for light parallel to the axis."""
    y, u = lens.paraxial.marginal_ray()
    return -value(y[-2]) / value(u[-2])


def chief_ray_height(lens):
    lens.ray_tracer.set_aiming("robust")
    try:
        return abs(value(lens.trace_generic(0, 1, 0, 0, WAVELENGTH).y))
    except ValueError:  # no chief ray found
        return np.nan


lens = build(ROWS, EPD, HALF_FIELD)
out = {"f": value(lens.paraxial.f2())}
# From surface 15, the last one with power.
out["bf"] = paraxial_focus(lens) + sum(thickness for _, thickness, _ in ROWS[14:-1])
out["ih"] = chief_ray_height(lens)
for number, front in ELEMENTS.items():
    radius, thickness, _ = ROWS[front]  # the rear surface, with air behind it
    pair = [ROWS[front - 1], (radius, thickness, None)]
    out[f"f_element{number}"] = value(build(pair, 0.1, first=front, stop=1).paraxial.f2())
print(json.dumps(out))
