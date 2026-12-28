"""US9405108B2/example-10: camera lens, 14 elements, 10 mm, f/2.5. Optiland 0.7.1.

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
    (52.0248, 2.292, (1.7725, 49.6)),  # 1
    (-224.496, 0.81, None),
    (27.1867, 0.884, (1.72916, 54.68)),
    (12.9092, 3.868, None),
    (-24.9555, 0.851, (1.84666, 23.78)),  # 5
    (33.2739, 6.805, None),
    (-18.0197, 0.871, (1.618, 63.33)),
    (198.0251, 3.273, (1.62004, 36.26)),
    (-16.3825, 11.435, None),
    (54.5372, 2.145, (1.834, 37.16)),  # 10
    (-54.5372, 0.858, None),
    (-35.5941, 1.986, (1.51633, 64.14)),
    (-98.9794, 26.664, None),
    (30.3174, 2.34, (1.497, 81.54)),
    (-55.7848, 0.194, None),  # 15
    (INF, 4.642, None),  # 16: stop
    (-34.6819, 0.595, (1.51742, 52.43)),
    (14.9128, 0.616, None),
    (90.352, 2.725, (1.48749, 70.23)),
    (-8.1243, 0.277, None),  # 20
    (-7.6801, 1.196, (1.804, 46.57)),
    (28.1539, 3.835, (1.497, 81.54)),
    (-19.0052, 0.2, None),
    (125.33, 4.457, (1.497, 81.54)),
    (-12.7151, 0.472, None),  # 25
    (31.7787, 2.138, (1.497, 81.54)),
    (-70.6195, 7.153, None),
    (INF, 27.804, (1.51633, 64.14)),
    (INF, 1.192, (1.50847, 61.19)),
    (INF, 0.001961, None),  # 30
]


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US9405108B2/example-10")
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


def paraxial_focus(lens):
    """Distance from the last surface of the table, for light parallel to the axis."""
    y, u = lens.paraxial.marginal_ray()
    return -value(y[-2]) / value(u[-2])


def chief_ray_height(lens):
    try:
        return abs(value(lens.trace_generic(0, 1, 0, 0, WAVELENGTH).y))
    except ValueError:  # no chief ray found
        return np.nan


out = {"f": value(lens.paraxial.f2())}
# From surface 27, the last one with power, with the plates as thickness / index.
out["bf"] = paraxial_focus(lens) + (
    sum(t / (glass[0] if glass else 1) for _, t, glass in ROWS[26:-1])
)
out["ih"] = chief_ray_height(lens)
print(json.dumps(out))
