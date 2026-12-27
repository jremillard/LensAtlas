"""US12105266B2/embodiment-2: miniature camera lens, 6 elements, 3.495 mm, f/1.82. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 3.495 / 1.82
HALF_FIELD = 42.055

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.363, None),  # 1: stop
    (1.382, 0.501, (1.618, 63.4)),
    (3.32, 0.134, None),
    (10.003, 0.203, (1.67, 19.39)),
    (5.373, 0.21, None),  # 5
    (-302.11, 0.296, (1.5444, 55.82)),
    (-233.585, 0.171, None),
    (5.432, 0.24, (1.6153, 25.94)),
    (4.089, 0.327, None),
    (12.497, 0.634, (1.5444, 55.82)),  # 10
    (-1.385, 0.254, None),
    (-3.871, 0.343, (1.5346, 55.69)),
    (1.424, 0.283, None),
    (INF, 0.11, (1.5168, 64.17)),
    (INF, 0.486, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    2: (-0.6269, 1.7715e-02, 1.3746e-01, -6.2372e-01, 1.8729e+00, -3.5138e+00, 4.0073e+00, -2.6404e+00, 8.3299e-01, -7.8031e-02),
    3: (10.431, -8.3525e-02, -6.2679e-02, -1.2315e-01, 1.399e+00, -6.4588e+00, 1.537e+01, -2.0507e+01, 1.4533e+01, -4.3005e+00),
    4: (75.494, -9.249e-02, 1.8246e-01, -9.8491e-01, 5.5876e+00, -1.7369e+01, 3.2184e+01, -3.5277e+01, 2.1182e+01, -5.3376e+00),
    5: (6.3791, -1.8339e-02, 4.4989e-02, 1.7072e+00, -1.5072e+01, 7.8626e+01, -2.3937e+02, 4.2296e+02, -4.0245e+02, 1.6024e+02),
    6: (-999.0, -1.0165e-01, -7.9895e-02, 1.564e+00, -1.3397e+01, 5.9258e+01, -1.5769e+02, 2.5333e+02, -2.2768e+02, 8.8391e+01),
    7: (999.0, -1.9137e-01, -8.014e-02, 2.9833e+00, -1.8939e+01, 6.1999e+01, -1.218e+02, 1.4382e+02, -9.4327e+01, 2.6507e+01),
    8: (-382.52, -1.8775e-01, -8.4721e-01, 4.9966e+00, -1.7307e+01, 3.8497e+01, -5.608e+01, 5.1596e+01, -2.7036e+01, 6.1071e+00),
    9: (-35.638, -3.452e-01, 4.6975e-01, -1.3e+00, 3.1203e+00, -5.2203e+00, 5.6015e+00, -3.549e+00, 1.1995e+00, -1.6672e-01),
    10: (24.723, -3.2411e-02, -5.0849e-02, 6.5715e-02, -4.8835e-02, -1.0729e-02, 3.2412e-02, -1.6286e-02, 3.4298e-03, -2.7035e-04),
    11: (-3.0203, 9.2297e-02, -2.2061e-01, 3.7506e-01, -3.4075e-01, 1.7869e-01, -5.6579e-02, 1.071e-02, -1.1176e-03, 4.9496e-05),
    12: (-0.80994, -3.3204e-01, 3.2509e-01, -1.8841e-01, 8.1678e-02, -2.5582e-02, 5.4087e-03, -7.2188e-04, 5.4721e-05, -1.7957e-06),
    13: (-10.823, -1.9179e-01, 1.6434e-01, -1.0161e-01, 4.2318e-02, -1.1912e-02, 2.2064e-03, -2.5597e-04, 1.6899e-05, -4.8689e-07),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8, 5: 10, 6: 12}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle=0.0, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US12105266B2/embodiment-2")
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
