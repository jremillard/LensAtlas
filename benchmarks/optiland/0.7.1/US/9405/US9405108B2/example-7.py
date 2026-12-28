"""US9405108B2/example-7: camera lens, 14 elements, 10 mm, f/2.5. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 16
EPD = 10 / 2.5
HALF_FIELD = 24.3

ROWS = [  # radius, thickness, (index, Abbe number)
    (57.1672, 2.57, (1.63854, 55.38)),  # 1
    (-119.3632, 1.522, None),
    (28.2685, 1.054, (1.7725, 49.6)),
    (13.3522, 3.773, None),
    (-22.6907, 0.851, (1.80518, 25.42)),  # 5
    (30.2483, 5.724, None),
    (-16.7245, 0.871, (1.63854, 55.38)),
    (-72.0209, 2.441, (1.738, 32.26)),
    (-16.5806, 12.639, None),
    (40.8653, 2.529, (1.72047, 34.71)),  # 10
    (-40.8653, 0.13, None),
    (-35.7758, 0.758, (1.62004, 36.26)),
    (-100.5522, 30.119, None),
    (33.8872, 2.758, (1.497, 81.54)),
    (-50.95, 0.794, None),  # 15
    (INF, 1.986, None),  # 16: stop
    (-20.9424, 1.162, (1.51742, 52.43)),
    (16.4127, 0.583, None),
    (56.7932, 3.028, (1.48749, 70.23)),
    (-8.262, 0.021, None),  # 20
    (-8.1912, 1.196, (1.788, 47.37)),
    (43.9783, 3.875, (1.497, 81.54)),
    (-17.3897, 0.081, None),
    (77.6965, 4.212, (1.497, 81.54)),
    (-15.0184, 0.475, None),  # 25
    (43.2833, 1.986, (1.497, 81.54)),
    (-57.6954, 7.164, None),
    (INF, 27.804, (1.51633, 64.14)),
    (INF, 1.192, (1.50847, 61.19)),
    (INF, 0.001507, None),  # 30
]


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US9405108B2/example-7")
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
