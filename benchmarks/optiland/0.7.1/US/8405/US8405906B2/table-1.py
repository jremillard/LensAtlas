"""US8405906B2/table-1: camera lens, 18 elements, 71.4 mm, f/2.83. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 16
EPD = 71.4 / 2.83
HALF_FIELD = 17.345

ROWS = [  # radius, thickness, (index, Abbe number)
    (135.3046, 2.2, (1.84666, 23.78)),  # 1
    (84.6206, 10.0, (1.58913, 61.16)),
    (-768.6706, 0.2, None),
    (112.2198, 7.0, (1.5186, 69.98)),
    (760.7104, 7.11, None),  # 5
    (-797.8831, 2.0, (1.816, 46.62)),
    (56.9896, 8.07, None),
    (-63.7893, 2.0, (1.7432, 49.31)),
    (53.4139, 6.51, (1.84666, 23.78)),
    (-576.4232, 45.43, None),  # 10
    (-394.375, 3.0, (1.84666, 23.78)),
    (-207.4593, 0.1, None),
    (145.4412, 8.71, (1.49782, 82.52)),
    (-46.1432, 2.0, (1.71736, 29.52)),
    (-82.4451, 27.71, None),  # 15
    (INF, 1.0, None),  # 16: stop
    (61.2996, 5.88, (1.62299, 58.22)),
    (-189.9183, 2.0, (1.69895, 30.13)),
    (6085.4791, 6.65, None),
    (44.1247, 7.96, (1.49782, 82.52)),  # 20
    (240.1185, 4.5, None),
    (-393.4342, 7.0, (1.84666, 23.78)),
    (-55.6644, 2.0, (1.6228, 57.03)),
    (39.7431, 4.72, None),
    (-83.3602, 2.0, (1.84666, 23.78)),  # 25
    (48.9943, 3.82, None),
    (427.3471, 4.12, (1.61293, 36.96)),
    (-51.6607, 0.1, None),
    (146.5531, 2.0, (1.49782, 82.52)),
    (218.9414, 24.35, None),  # 30
    (53.4574, 7.33, (1.49782, 82.52)),
    (-500.0, 42.110991, None),
]


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US8405906B2/table-1")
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
