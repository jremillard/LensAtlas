"""US12265204B2/embodiment-1: miniature camera lens, 6 elements, 3.685 mm, f/2.8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 3.685 / 2.8
HALF_FIELD = 35.64

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.102, None),  # 1: stop
    (1.808, 0.832, (1.5352, 56.09)),
    (-22.295, 0.395, None),
    (-2.438, 0.306, (1.6713, 19.24)),
    (-3.833, 0.05, None),  # 5
    (12732.636, 0.471, (1.547, 47.14)),
    (63353.187, 0.106, None),
    (-1.823, 0.3, (1.6713, 19.24)),
    (-3.312, 0.073, None),
    (1.86, 0.486, (1.5587, 4.95)),  # 10
    (-13.308, 0.308, None),
    (1.512, 0.315, (1.5464, 47.02)),
    (0.763, 0.218, None),
    (INF, 0.21, (1.5163, 64.14)),
    (INF, 0.64, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    2: (0.0, -1.7574e-02, -1.0056e-01, 1.269e+00, -1.0719e+01, 5.2978e+01, -1.5843e+02, 2.7915e+02, -2.6479e+02, 1.0316e+02),
    3: (0.0, -9.0994e-02, -4.9306e-03, -7.1302e-01, 4.4456e+00, -1.6997e+01, 3.9576e+01, -5.459e+01, 4.095e+01, -1.283e+01),
    4: (0.0, -1.3986e-02, 1.5783e-01, -2.9564e+00, 1.4717e+01, -4.1653e+01, 7.1122e+01, -7.0721e+01, 3.7195e+01, -7.7916e+00),
    5: (0.0, 2.8047e-01, -1.0667e+00, 4.1579e+00, -1.489e+01, 3.7792e+01, -6.1817e+01, 6.1278e+01, -3.3304e+01, 7.5992e+00),
    6: (0.0, 2.095e-01, -1.7986e+00, 8.4286e+00, -2.7319e+01, 5.6475e+01, -7.2828e+01, 5.5594e+01, -2.2593e+01, 3.6757e+00),
    7: (0.0, -2.3744e-01, -1.5259e-01, 1.8526e+00, -5.2259e+00, 8.2863e+00, -8.4666e+00, 5.5792e+00, -2.1696e+00, 3.7736e-01),
    8: (0.96364, -2.9546e-01, 2.2302e+00, -7.4982e+00, 1.6934e+01, -2.5429e+01, 2.4695e+01, -1.4788e+01, 4.9497e+00, -7.0917e-01),
    9: (3.8677, -4.1112e-01, 1.6956e+00, -4.5185e+00, 7.9999e+00, -9.2253e+00, 6.8337e+00, -3.118e+00, 7.9469e-01, -8.6429e-02),
    10: (-6.256, 1.3527e-01, -4.2497e-01, 4.6723e-01, -2.3585e-01, -1.4277e-02, 7.0045e-02, -3.1035e-02, 5.8257e-03, -4.1663e-04),
    11: (-30.0, 5.1407e-01, -1.1706e+00, 1.5139e+00, -1.2399e+00, 6.5016e-01, -2.1865e-01, 4.5678e-02, -5.3988e-03, 2.7693e-04),
    12: (-14.472, -3.13e-01, -4.3176e-02, 2.4268e-01, -1.6641e-01, 5.5032e-02, -9.7442e-03, 8.5408e-04, -2.4054e-05, -7.4629e-07),
    13: (-4.5982, -2.7201e-01, 2.0197e-01, -1.0049e-01, 3.1379e-02, -5.069e-03, 1.7086e-05, 1.4043e-04, -2.1774e-05, 1.0895e-06),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8, 5: 10, 6: 12}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle=0.0, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US12265204B2/embodiment-1")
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
