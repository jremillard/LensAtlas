"""US10254520B2/example-3: camera lens, 18 elements, 80 mm, f/4.61. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 13
EPD = 80 / 4.61
HALF_FIELD = 14.97

ROWS = [  # radius, thickness, (index, Abbe number)
    (243.908, 6.26, (1.755, 52.34)),  # 1
    (-211.556, 1.0, (1.79504, 28.69)),
    (718.913, 0.1, None),
    (111.535, 4.424, (1.49782, 82.57)),
    (2560.718, 2.0, None),  # 5
    (674.846, 1.0, (1.804, 46.6)),
    (39.092, 3.227, None),
    (60.0, 2.0, (1.6727, 32.19)),
    (29.083, 5.961, (1.902, 25.26)),
    (64.76, 36.135, None),  # 10
    (268.628, 2.952, (1.72916, 54.61)),
    (-134.879, 27.783, None),
    (INF, 2.569, None),  # 13: stop
    (-34.187, 7.22, (1.61266, 44.46)),
    (56.785, 1.572, None),  # 15
    (120.185, 3.59, (1.51742, 52.2)),
    (-35.826, 5.647, None),
    (103.298, 1.378, (1.804, 46.6)),
    (211.385, 0.1, None),
    (39.995, 6.407, (1.85026, 32.35)),  # 20
    (35.723, 1.719, None),
    (218.536, 3.153, (1.57957, 53.74)),
    (-37.405, 5.197, None),
    (-35.12, 1.0, (1.902, 25.26)),
    (-69.299, 0.1, None),  # 25
    (60.453, 4.946, (1.49782, 82.57)),
    (-48.385, 8.437, (1.80518, 25.45)),
    (-44.915, 10.165, None),
    (-139.3, 1.261, (1.7725, 49.62)),
    (32.746, 5.296, None),  # 30
    (-64.074, 2.623, (1.84666, 23.8)),
    (-46.215, 13.092, None),
    (37.231, 2.934, (1.66755, 41.87)),
    (46.426, 45.019282, None),
]


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US10254520B2/example-3")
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
out["bf"] = paraxial_focus(lens)
out["ih"] = chief_ray_height(lens)
print(json.dumps(out))
