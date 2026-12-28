"""US11828917B2/table-1: miniature camera lens, 8 elements, 6.69 mm, f/1.59. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 5
EPD = 6.69 / 1.59
HALF_FIELD = 41.1

ROWS = [  # radius, thickness, (index, Abbe number)
    (2.614, 1.229, (1.544, 56.1)),  # 1
    (13.25, 0.03, None),
    (8.382, 0.26, (1.671, 19.2)),
    (4.6, 0.513, None),
    (36.246, 0.294, (1.671, 19.2)),  # 5: stop
    (18.692, 0.179, None),
    (21.884, 0.421, (1.544, 56.1)),
    (44.944, 0.311, None),
    (11.403, 0.345, (1.544, 56.1)),
    (15.697, 0.587, None),  # 10
    (8.331, 0.374, (1.568, 37.4)),
    (3.991, 0.257, None),
    (2.768, 0.688, (1.544, 56.1)),
    (46.96, 0.974, None),
    (-5.807, 0.4, (1.544, 56.1)),  # 15
    (4.658, 0.108, None),
    (INF, 0.11, (1.517, 64.2)),
    (INF, 0.745, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    1: (-1.020906, -2.031e-02, 1.081e-01, -2.463e-01, 3.636e-01, -3.645e-01, 2.558e-01, -1.275e-01, 4.525e-02, 1.127e-02),
    2: (-1.020906, -2.031e-02, 1.081e-01, -2.463e-01, 3.636e-01, -3.645e-01, 2.558e-01, -1.275e-01, 4.525e-02, 1.127e-02),
    3: (16.556932, -2.713e-02, 2.796e-02, -1.927e-02, -2.871e-02, 1.407e-01, -2.581e-01, 2.842e-01, -2.078e-01, 1.047e-01),
    4: (2.4401366, -5.124e-03, -3.145e-02, 2.723e-01, -1.1e+00, 2.735e+00, -4.521e+00, 5.176e+00, -4.197e+00, 2.43e+00),
    5: (0.0, 1.589e-02, -2.478e-01, 1.109e+00, -3.201e+00, 6.302e+00, -8.759e+00, 8.778e+00, -6.41e+00, 3.412e+00),
    6: (91.031791, -3.822e-02, 1.395e-01, -5.562e-01, 1.396e+00, -2.349e+00, 2.755e+00, -2.302e+00, 1.388e+00, 6.045e-01),
    7: (98.73369, -2.421e-02, 9.052e-02, -4.2e-01, 1.214e+00, -2.342e+00, 3.122e+00, -2.955e+00, 2.014e+00, 9.924e-01),
    8: (66.244315, -4.555e-02, 1.596e-01, -5.245e-01, 1.098e+00, -1.548e+00, 1.526e+00, -1.077e+00, 5.507e-01, 2.039e-01),
    9: (0.0, -3.292e-02, 1.251e-02, -1.042e-01, 3.161e-01, -5.799e-01, 7.14e-01, -6.144e-01, 3.759e-01, 1.642e-01),
    10: (0.0, -3.512e-02, 4.726e-02, -1.521e-01, 2.738e-01, -3.23e-01, 2.649e-01, -1.556e-01, 6.634e-02, 2.057e-02),
    11: (0.0, -5.627e-02, 4.252e-02, -3.306e-02, 2.226e-02, -1.308e-02, 5.909e-03, -1.877e-03, 3.912e-04, 4.7e-05),
    12: (-35.09315, -5.981e-02, 1.11e-02, 1.837e-02, -2.576e-02, 1.793e-02, -8.302e-03, 2.748e-03, 6.64e-04, 1.167e-04),
    13: (-9.846913, -2.459e-03, -1.477e-02, 1.42e-02, -9.213e-03, 3.825e-03, 1.065e-03, 2.06e-04, -2.82e-05, 2.755e-06),
    14: (75.36404, 2.506e-02, -1.717e-02, 9.374e-03, -4.92e-03, 1.903e-03, -5.11e-04, 9.666e-05, -1.3e-05, 1.263e-06),
    15: (-1.857813, -7.187e-02, 3.797e-02, -1.566e-02, 4.787e-03, -1e-03, 1.438e-04, -1.45e-05, 1.05e-06, -5.44e-08),
    16: (-27.0145, -4.984e-02, 2.472e-02, -9.583e-03, 2.653e-03, -5.21e-04, 7.37e-05, -7.61e-06, 5.776e-07, -3.22e-08),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 3, 3: 5, 4: 7, 5: 9, 6: 11, 7: 13, 8: 15}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle=0.0, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US11828917B2/table-1")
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
# From surface 16, the last one with power.
out["bf"] = paraxial_focus(lens) + sum(thickness for _, thickness, _ in ROWS[15:-1])
out["ih"] = chief_ray_height(lens)
for number, front in ELEMENTS.items():
    radius, thickness, _ = ROWS[front]  # the rear surface, with air behind it
    pair = [ROWS[front - 1], (radius, thickness, None)]
    out[f"f_element{number}"] = value(build(pair, 0.1, first=front, stop=1).paraxial.f2())
print(json.dumps(out))
