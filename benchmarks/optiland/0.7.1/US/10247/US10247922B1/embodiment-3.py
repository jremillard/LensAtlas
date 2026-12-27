"""US10247922B1/embodiment-3: miniature camera lens, 7 elements, 3.884 mm, f/2.16. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 3.884 / 2.16

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, 0.0, None),  # 1: stop
    (2.849, 0.24, (1.6355, 23.97)),
    (1.388, 0.04, None),
    (1.964, 0.489, (1.5352, 56.09)),
    (22.239, 0.04, None),  # 5
    (28.547, 0.328, (1.5352, 56.09)),
    (-5.167, 0.15, None),
    (1.831, 0.384, (1.6355, 23.97)),
    (2.05, 1.2, None),
    (-3.083, 0.392, (1.755, 51.16)),  # 10
    (-1.773, 0.03, None),
    (15.368, 0.814, (1.5352, 56.09)),
    (8.831, 0.09, None),
    (2.059, 0.32, (2.0018, 19.32)),
    (1.284, 0.428, None),  # 15
    (INF, 0.21, (1.5168, 64.17)),
    (INF, 0.5, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-20.052, -8.9152e-02, -5.2603e-03, 2.4056e-02, -2.5855e-02, 7.6109e-03, 9.2465e-03, -6.0169e-03),
    3: (-5.634, -7.2926e-02, -2.2719e-02, 3.4539e-02, -2.8536e-03, -6.5778e-03, 4.7053e-04, -2.423e-03),
    4: (0.4367, -1.4729e-01, 7.2147e-02, -6.6595e-05, -9.2427e-03, 8.2528e-04, 9.3517e-04, 1.7233e-03),
    5: (0.0, -1.0749e-01, 4.7341e-02, 2.5956e-03, -7.3273e-03, -1.0913e-02, -1.094e-03, 1.3956e-02),
    6: (0.0, 7.8799e-03, -5.9311e-03, -4.3109e-03, -1.3232e-02, 0.0, 0.0, 0.0),
    7: (0.0, 8.253e-03, 4.88e-02, -2.4304e-02, -1.3276e-02, 4.4322e-03, 5.4405e-03, -6.4325e-03),
    8: (0.46985, -1.1166e-01, 3.5858e-02, -1.9837e-02, 9.4406e-04, -9.8542e-04, 2.5414e-03, -2.6468e-03),
    9: (0.46762, -7.1386e-02, -1.1162e-02, 2.0489e-03, 3.1487e-03, -3.1722e-03, -2.6697e-03, 8.6675e-04),
    10: (3.2444, 3.5847e-02, 1.194e-02, -4.1535e-03, -1.233e-03, 7.9311e-05, 1.2563e-04, 3.7435e-07),
    11: (-3.3857, -1.7681e-02, 2.854e-02, -6.2311e-03, -7.5228e-04, 5.5229e-05, 2.0012e-05, 3.6797e-05),
    12: (-70.434, -1.0998e-02, 2.5494e-03, 2.6037e-04, 2.454e-05, -3.3092e-05, 4.0546e-06, -1.1199e-07),
    13: (9.5557, -4.9961e-03, -6.3181e-03, 4.7215e-04, -9.9825e-06, -3.0606e-06, -8.4127e-07, 2.4106e-07),
    14: (-12.822, -3.9091e-02, 6.4859e-04, 2.8462e-05, -2.0916e-06, -6.9432e-07, 1.9602e-07, 7.8596e-08),
    15: (-5.6932, -4.2377e-02, 5.7745e-03, -3.8108e-04, -6.0711e-06, 1.1476e-06, 1.5147e-07, -1.2644e-08),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8, 5: 10, 6: 12, 7: 14}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US10247922B1/embodiment-3")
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
    lens.wavelengths.add(WAVELENGTH, is_primary=True)
    return lens


lens = build(ROWS, EPD)
out = {"f": value(lens.paraxial.f2())}
for number, front in ELEMENTS.items():
    radius, thickness, _ = ROWS[front]  # the rear surface, with air behind it
    pair = [ROWS[front - 1], (radius, thickness, None)]
    out[f"f_element{number}"] = value(build(pair, 0.1, first=front, stop=1).paraxial.f2())
print(json.dumps(out))
