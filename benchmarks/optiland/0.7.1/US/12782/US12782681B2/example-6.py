"""US12782681B2/example-6: wide-angle lens, 6 elements, 2.945 mm, f/2.57. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 3
EPD = 2.945 / 2.57
HALF_FIELD = 52.76

ROWS = [  # radius, thickness, (index, Abbe number)
    (-2.624, 0.4, (1.53504, 55.7)),  # 1
    (-6.036, 0.72, None),
    (INF, 0.13, None),  # 3: stop
    (-8.191, 0.66, (1.53504, 55.7)),
    (-2.039, 0.32, None),  # 5
    (7.725, 1.21, (1.53504, 55.7)),
    (-2.594, 0.28, None),
    (-0.843, 0.35, (1.6707, 19.3)),
    (-1.269, 0.1, None),
    (3.121, 0.85, (1.5439, 56)),  # 10
    (64.912, 0.23, None),
    (2.437, 0.55, (1.6707, 19.3)),
    (1.439, 0.6, None),
    (INF, 0.5, (1.51633, 64.1)),
    (INF, 0.4, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    1: (-10.0, 6.03554e-02, -1.59995e-02, 2.99761e-03, -2.94646e-04, 1.17489e-05),
    2: (-9.96687, 1.33583e-01, -3.64447e-02, 2.32001e-02, -1.21158e-02, 3.96097e-03),
    4: (0.0, -7.63143e-02, -3.08724e-02, -2.90072e-02, -2.44607e-02, 0.0),
    5: (0.0, -7.2844e-02, -1.77884e-02, 1.38527e-02, -2.51818e-02, 0.0),
    6: (0.0, -3.11454e-02, 1.41508e-02, -6.95509e-03, -3.06658e-05, 0.0),
    7: (0.0, -4.49178e-02, 1.48582e-02, -5.71955e-03, 2.46606e-04, 0.0),
    8: (-1.87509, 5.63301e-03, 2.49331e-02, -8.76314e-03, 1.18459e-03, 0.0),
    9: (-1.54008, 7.3624e-02, -2.05254e-02, 8.26123e-03, -1.1472e-03, 0.0),
    10: (-8.66931, 1.10526e-02, -6.33933e-03, -1.89969e-04, 8.46076e-05, 0.0),
    11: (626.56, 5.48271e-02, -2.1099e-02, 2.7263e-03, -1.5554e-04, 0.0),
    12: (-0.37667, -8.12549e-02, 3.99403e-03, 9.77794e-04, -1.72885e-04, 6.42501e-06),
    13: (-3.16175, -4.63295e-02, 7.65771e-03, -6.88444e-04, 3.3971e-05, -7.98143e-07),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 4, 3: 6, 4: 8, 5: 10}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle=0.0, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US12782681B2/example-6")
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
# From surface 13, the last one with power, with the plates as thickness / index.
out["bf"] = paraxial_focus(lens) + (
    sum(t / (glass[0] if glass else 1) for _, t, glass in ROWS[12:-1])
)
out["ih"] = chief_ray_height(lens)
for number, front in ELEMENTS.items():
    radius, thickness, _ = ROWS[front]  # the rear surface, with air behind it
    pair = [ROWS[front - 1], (radius, thickness, None)]
    out[f"f_element{number}"] = value(build(pair, 0.1, first=front, stop=1).paraxial.f2())
print(json.dumps(out))
