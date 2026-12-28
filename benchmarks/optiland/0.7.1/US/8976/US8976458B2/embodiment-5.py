"""US8976458B2/embodiment-5: telephoto lens, 17 elements, 146.215 mm, f/2.91. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 15
EPD = 146.215 / 2.91
HALF_FIELD = 4.198

ROWS = [  # radius, thickness, (index, Abbe number)
    (64.7438, 3.8863, (1.92286, 20.9)),  # 1
    (124.6093, 11.9408, None),
    (63.7149, 4.6431, (1.437, 95.1)),
    (240.3845, 0.2, None),
    (45.638, 6.1479, (1.59349, 67)),  # 5
    (770.6956, 1.6, (1.90366, 31.3)),
    (66.9179, 4.1947, None),
    (35.0, 1.9473, (1.497, 81.6)),
    (40.0, 0.2, None),
    (36.78, 1.3, (2.001, 29.1)),  # 10
    (22.147, 6.9627, (1.437, 95.1)),
    (145.6278, 2.0, None),
    (115.9077, 1.05, (1.62041, 60.3)),
    (38.0267, 12.4586, None),
    (INF, 2.0, None),  # 15: stop
    (84.6726, 3.2718, (1.7725, 49.6)),
    (-28.8255, 1.0, (1.74077, 27.8)),
    (21.9249, 2.6113, None),
    (35.519, 2.5607, (1.883, 40.8)),
    (-139.2717, 2.338, None),  # 20
    (-51.7022, 1.2, (1.92286, 20.9)),
    (16.766, 6.8309, (1.84666, 23.8)),
    (-20.1465, 0.8, (1.8042, 46.5)),
    (49.9259, 10.7942, None),
    (-890.0974, 2.7633, (1.84666, 23.8)),  # 25
    (-28.0037, 1.0, (1.5168, 64.2)),
    (-63.9542, 6.9924, None),
    (-24.8863, 1.2323, (1.5168, 64.2)),
    (-21.2838, 32.6144, None),
]


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US8976458B2/embodiment-5")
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
lens.fields.add(y=HALF_FIELD)
lens.wavelengths.add(WAVELENGTH, is_primary=True)
lens.ray_tracer.set_aiming("robust")


def chief_ray_height(lens):
    try:
        return abs(value(lens.trace_generic(0, 1, 0, 0, WAVELENGTH).y))
    except ValueError:  # no chief ray found
        return np.nan


out = {"f": value(lens.paraxial.f2())}
out["ih"] = chief_ray_height(lens)
print(json.dumps(out))
