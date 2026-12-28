"""US11686926B2/example-1: telephoto lens, 17 elements, 392 mm, f/2.88. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 17
EPD = 392 / 2.88
HALF_FIELD = 3.1225

ROWS = [  # radius, thickness, (index, Abbe number)
    (1200.3702, 5.0, (1.5168, 63.88)),  # 1
    (1199.7895, 1.0, None),
    (250.7159, 16.414, (1.43385, 95.25)),
    (-766.9715, 45.0, None),
    (158.9944, 18.72, (1.43385, 95.25)),  # 5
    (-400.0, 2.261, None),
    (-377.2918, 6.0, (1.61266, 44.46)),
    (461.797, 95.451, None),
    (70.0576, 4.0, (1.795, 45.31)),
    (47.5719, 11.944, (1.49782, 82.57)),  # 10
    (1223.8482, 13.847, None),
    (-546.4128, 2.5, (1.8061, 40.97)),
    (76.7318, 6.996, None),
    (-241.8168, 4.5, (1.6594, 26.87)),
    (-56.6228, 2.5, (1.48749, 70.32)),  # 15
    (234.8099, 33.495, None),
    (INF, 5.1, None),  # 17: stop
    (95.5702, 6.0, (1.755, 52.33)),
    (-75.3662, 1.8, (1.80809, 22.74)),
    (-757.8081, 4.5, None),  # 20
    (279.8087, 4.7, (1.74971, 24.66)),
    (-82.7607, 1.8, (1.59319, 67.9)),
    (50.0447, 3.39, None),
    (-226.0744, 1.8, (1.83481, 42.73)),
    (105.6328, 4.25, None),  # 25
    (INF, 0.25, None),
    (105.0729, 3.7, (1.6968, 55.52)),
    (-158.4684, 0.1, None),
    (92.2518, 4.0, (1.72047, 34.71)),
    (-129.1724, 1.8, (1.92119, 23.96)),  # 30
    (404.5216, 7.5, None),
    (INF, 1.5, (1.5168, 63.88)),
    (INF, 74.503211, None),
]


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US11686926B2/example-1")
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
