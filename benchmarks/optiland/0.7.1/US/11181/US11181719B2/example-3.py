"""US11181719B2/example-3: miniature camera lens, 7 elements, 4.65 mm, f/1.8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 4
EPD = 4.65 / 1.8
HALF_FIELD = 40.0

ROWS = [  # radius, thickness, (index, Abbe number)
    (1.82391792, 0.7125976, (1.546, 56.114)),  # 1
    (7.84659281, 0.0641189, None),
    (7.25645695, 0.2, (1.669, 20.353)),
    (3.22746768, 0.1833442, None),  # 4: stop
    (3.55978049, 0.289782, (1.546, 56.114)),  # 5
    (5.37540447, 0.3323457, None),
    (108.917864, 0.3185673, (1.546, 56.114)),
    (-25.473189, 0.3581803, None),
    (-10.246565, 0.32, (1.658, 21.494)),
    (-2511.6237, 0.1796019, None),  # 10
    (2.24163583, 0.5032143, (1.658, 21.494)),
    (2.29949488, 0.405792, None),
    (2.25160113, 0.563893, (1.537, 55.711)),
    (1.62924582, 0.1385632, None),
    (INF, 0.11, (1.519, 64.197)),  # 15
    (INF, 0.7200239, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A18
    1: (-0.05681, -3.82e-03, 5.709e-03, -1.903e-02, 1.7159e-02, -9.24e-03, 1.372e-03, -9.6e-05, 0.0),
    2: (-25.6173, -1.646e-02, -7.616e-02, 1.32063e-01, -1.1427e-01, 5.4558e-02, -1.426e-02, 1.526e-03, 0.0),
    3: (-23.4928, -3.092e-02, -7.642e-02, 2.05444e-01, -2.0566e-01, 1.15946e-01, -3.485e-02, 4.323e-03, 0.0),
    4: (-2.4185, -2.9e-02, -2.587e-02, 1.1758e-01, -1.178e-01, 4.8002e-02, 1.085e-02, -9.84e-03, 0.0),
    5: (1.638831, -5.58e-02, 1.053e-03, -2.38e-02, 7.7823e-02, -7.273e-02, 5.4265e-02, -1.613e-02, 0.0),
    6: (-1.64854, -3.653e-02, -8.16e-03, 3.5786e-02, -8.42e-02, 1.48028e-01, -1.0368e-01, 3.1151e-02, 0.0),
    7: (99.0, -7.525e-02, 4.3317e-02, -2.362e-01, 4.48729e-01, -4.7604e-01, 2.73589e-01, -6.373e-02, 0.0),
    8: (87.32309, -4.708e-02, 3.053e-03, -9.209e-02, 1.3981e-01, -1.0712e-01, 4.5592e-02, -7.72e-03, 0.0),
    9: (3.284997, 4.5871e-02, -1.2833e-01, 1.59561e-01, -1.6448e-01, 9.4896e-02, -2.78e-02, 3.303e-03, 0.0),
    10: (-99.0, -3.644e-02, -3.317e-02, 6.3386e-02, -6.646e-02, 3.3384e-02, -7.63e-03, 6.44e-04, 0.0),
    11: (-16.0412, 4.354e-03, -6.522e-02, 5.9141e-02, -4.06e-02, 1.4529e-02, -2.41e-03, 1.49e-04, 0.0),
    12: (-18.2699, -2.906e-02, 1.6429e-02, -1.576e-02, 5.873e-03, -1.16e-03, 1.24e-04, -5.6e-06, 0.0),
    13: (-0.89844, -3.3707e-01, 1.57271e-01, -4.452e-02, 7.967e-03, -8.5e-04, 4.89e-05, -1.1e-06, -5.4e-09),
    14: (-0.82188, -2.6788e-01, 1.25454e-01, -4.542e-02, 1.1249e-02, -1.79e-03, 1.73e-04, -9.2e-06, 2.05e-07),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 3, 3: 5, 4: 7, 5: 9, 6: 11, 7: 13}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle=0.0, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US11181719B2/example-3")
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
