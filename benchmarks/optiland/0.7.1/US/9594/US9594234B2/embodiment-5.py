"""US9594234B2/embodiment-5: telephoto lens, 27 elements, 122.4 mm, f/4.5. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 29
EPD = 122.4 / 4.5

ROWS = [  # radius, thickness, (index, Abbe number)
    (343.2915, 3.0, (1.834, 37.34)),  # 1
    (145.9091, 0.02, (1.56732, 42.84)),
    (145.9091, 10.05, (1.497, 81.61)),
    (-1465.0143, 0.3, None),
    (146.857, 9.3, (1.497, 81.61)),  # 5
    (-2192.233, 46.875, None),
    (247.8836, 4.5, (1.80518, 25.46)),
    (-60.9978, 0.01, (1.56732, 42.84)),
    (-60.9978, 1.6, (1.75243, 49.57)),
    (122.8808, 3.559, None),  # 10
    (-3272.8176, 1.5, (1.83888, 39.37)),
    (44.9185, 0.01, (1.56732, 42.84)),
    (44.9185, 3.514, (1.80518, 25.46)),
    (172.9348, 2.7259, None),
    (-65.8855, 1.5, (1.90366, 31.31)),  # 15
    (-8818.9517, 36.4322, None),
    (107.5605, 4.2567, (1.497, 81.61)),
    (-82.4101, 0.2, None),
    (131.8612, 3.5227, (1.48749, 70.44)),
    (-137.2545, 0.2, None),  # 20
    (74.0878, 5.3399, (1.48749, 70.44)),
    (-69.911, 0.01, (1.56732, 42.84)),
    (-69.911, 1.5, (1.90366, 31.31)),
    (-2310.5069, 13.5458, None),
    (-220.8383, 1.2, (1.7168, 45.46)),  # 25
    (29.9133, 0.01, (1.56732, 42.84)),
    (29.9133, 4.15, (1.8061, 33.27)),
    (95.4308, 5.0, None),
    (INF, 35.2507, None),  # 29: stop
    (80.8865, 4.12, (1.5086, 59.4)),  # 30
    (-64.5149, 0.2, None),
    (37.74, 5.42, (1.50623, 60.42)),
    (-57.023, 0.01, (1.56732, 42.84)),
    (-57.023, 1.3, (1.90366, 31.31)),
    (797.3134, 10.8554, None),  # 35
    (94.721, 1.3, (1.82563, 41.77)),
    (24.4742, 6.4, None),
    (-55.8634, 1.3, (1.48749, 70.44)),
    (25.9416, 0.01, (1.56732, 42.84)),
    (25.9416, 5.68, (1.65673, 32.7)),  # 40
    (-226.3658, 43.9427, None),
    (INF, 2.0, (1.5168, 64.2)),
    (INF, 1.0, None),
]


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US9594234B2/embodiment-5")
lens.surfaces.add(index=0, thickness=INF)
for i, (radius, thickness, glass) in enumerate(ROWS, start=1):
    lens.surfaces.add(
        index=i,
        radius=radius,
        thickness=thickness,
        material=AbbeMaterial(*glass, model="buchdahl") if glass else "air",
        is_stop=i == STOP,
    )
lens.surfaces.add(index=len(ROWS) + 1)
lens.set_aperture("EPD", EPD)
lens.fields.set_type("angle")
lens.fields.add(y=0)
lens.wavelengths.add(WAVELENGTH, is_primary=True)


out = {"f": value(lens.paraxial.f2())}
print(json.dumps(out))
