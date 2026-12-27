"""US8405906B2/table-3: camera lens, 18 elements, 71.4 mm, f/3.02. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 16
EPD = 71.4 / 3.02
HALF_FIELD = 17.355

ROWS = [  # radius, thickness, (index, Abbe number)
    (132.9995, 2.2, (1.84666, 23.78)),  # 1
    (84.7209, 10.0, (1.58913, 61.16)),
    (-834.212, 0.2, None),
    (117.08, 7.0, (1.5186, 69.98)),
    (678.4791, 3.67, None),  # 5
    (-1546.1457, 2.0, (1.816, 46.62)),
    (56.8411, 8.98, None),
    (-62.6006, 2.0, (1.7432, 49.31)),
    (56.2242, 6.73, (1.84666, 23.78)),
    (-404.4946, 45.46, None),  # 10
    (-205.668, 3.0, (1.84666, 23.78)),
    (-134.1959, 0.1, None),
    (135.3115, 8.69, (1.49782, 82.52)),
    (-49.3413, 2.0, (1.71736, 29.52)),
    (-91.3408, 32.22, None),  # 15
    (INF, 1.0, None),  # 16: stop
    (43.801, 2.0, (1.79504, 28.54)),
    (30.3927, 7.39, (1.62299, 58.22)),
    (240.2602, 13.61, None),
    (39.4652, 5.65, (1.49782, 82.52)),  # 20
    (-746.3544, 3.0, None),
    (-283.5358, 3.25, (1.84666, 23.78)),
    (-48.1954, 2.0, (1.734, 51.48)),
    (40.8414, 4.2, None),
    (-143.8841, 2.0, (1.85026, 32.35)),  # 25
    (37.3475, 7.99, None),
    (-461.0082, 3.3, (1.58267, 46.47)),
    (-67.5637, 0.1, None),
    (52.9042, 4.62, (1.49782, 82.52)),
    (500.0, 17.34, None),  # 30
    (70.3832, 5.75, (1.49782, 82.52)),
    (-500.0, 42.139398, None),
]


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US8405906B2/table-3")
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
