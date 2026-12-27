"""US12663614B2/example-1: camera lens, 6 elements, 4.303 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 5
EPD = 4.303 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius, thickness, (index, Abbe number)
    (-10.2396, 0.3753, (1.546, 56.241)),  # 1
    (-4.4483, 0.05, None),
    (2.2768, 0.3054, (1.619, 25.9402)),
    (1.9091, 0.3104, None),
    (INF, 0.2049, None),  # 5: stop
    (11.4563, 0.6556, (1.546, 56.241)),
    (-3.2842, 0.3742, None),
    (-2.603, 0.45, (1.6773, 19.2373)),
    (-6.8792, 0.5317, None),
    (132.9675, 0.8344, (1.546, 56.241)),  # 10
    (-2.2669, 0.7245, None),
    (2.0456, 0.64, (1.5369, 55.6518)),
    (1.0556, 0.6276, None),
    (INF, 0.21, (1.5183, 64.1973)),
    (INF, 0.6362, None),  # 15
]

ELEMENTS = {1: 1, 2: 3, 3: 6, 4: 8, 5: 10, 6: 12}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US12663614B2/example-1")
    lens.surfaces.add(index=0, thickness=INF)
    for i, (radius, thickness, glass) in enumerate(table, start=1):
        lens.surfaces.add(
            index=i,
            radius=radius,
            thickness=thickness,
            material=AbbeMaterial(*glass, model="buchdahl") if glass else "air",
            is_stop=i == stop,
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
