"""US12399353B2/example-4: telephoto lens, 19 elements, 588 mm, f/4.0999. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 20
EPD = 588 / 4.0999
HALF_FIELD = 2.07659

ROWS = [  # radius, thickness, (index, Abbe number)
    (320.0114, 9.4987, (1.48749, 70.32)),  # 1
    (1556.2771, 70.0, None),
    (200.0, 14.7065, (1.433837, 95.16)),
    (-1850.8679, 66.5961, None),
    (112.1065, 14.0539, (1.433837, 95.16)),  # 5
    (-411.9826, 3.0994, None),
    (-271.7122, 2.6, (1.749504, 35.33)),
    (273.207, 41.9524, None),
    (-276.2752, 2.9954, (1.66382, 27.35)),
    (-151.1038, 0.1, None),  # 10
    (165.8791, 1.9, (1.8044, 39.61)),
    (56.1791, 10.0, (1.437001, 95.1)),
    (246.7321, 15.5701, None),
    (72.7085, 5.0, (1.627496, 59.24)),
    (437.2023, 4.2356, None),  # 15
    (608.4245, 1.4, (1.8044, 39.61)),
    (59.242, 15.3905, None),
    (1662.7369, 3.0, (1.80809, 22.74)),
    (-268.2959, 7.9411, None),
    (INF, 6.5, None),  # 20: stop
    (173.1949, 4.4983, (1.846663, 23.78)),
    (-93.9126, 1.2, (1.755, 52.33)),
    (68.9486, 3.7146, None),
    (-79.9737, 1.2, (1.72916, 54.61)),
    (319.8993, 8.0984, None),  # 25
    (65.6157, 3.8964, (1.64769, 33.72)),
    (-6303.3612, 57.0554, None),
    (1057.7056, 6.4549, (1.77047, 29.74)),
    (-30.539, 1.26, (1.92286, 20.88)),
    (-363.686, 0.1, None),  # 30
    (143.0814, 7.4994, (1.59551, 39.21)),
    (-33.2229, 1.2, (1.49782, 82.57)),
    (-1263.0104, 19.818, None),
    (-48.8063, 1.2, (1.8485, 43.79)),
    (-70.0018, 8.7649, None),  # 35
    (INF, 2.0, (1.5168, 64.13)),
    (INF, 32.954713, None),
]


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US12399353B2/example-4")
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
