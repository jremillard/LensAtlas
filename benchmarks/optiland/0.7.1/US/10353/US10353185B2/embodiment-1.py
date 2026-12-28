"""US10353185B2/embodiment-1: telephoto lens, 15 elements, 392.18 mm, f/2.9. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 14
EPD = 392.18 / 2.9
HALF_FIELD = 3.16

ROWS = [  # radius, thickness, (index, Abbe number)
    (292.465, 15.81, (1.48749, 70.45)),  # 1
    (-517.524, 29.13, None),
    (145.749, 21.85, (1.43387, 95.1)),
    (-310.36, 0.08, None),
    (-309.759, 4.3, (1.65412, 39.68)),  # 5
    (260.211, 26.17, None),
    (90.793, 15.28, (1.43387, 95.1)),
    (529.656, 0.25, None),
    (67.742, 6.0, (1.48749, 70.23)),
    (52.993, 29.99, None),  # 10
    (807.025, 6.6, (1.8081, 22.76)),
    (-149.923, 3.2, (1.834, 37.16)),
    (132.03, 81.82, None),
    (INF, 3.43, None),  # 14: stop
    (365.029, 6.38, (1.6516, 58.55)),  # 15
    (-64.603, 2.18, (1.84666, 23.78)),
    (-140.611, 4.43, None),
    (88.023, 4.87, (1.84666, 23.78)),
    (-141.829, 1.7, (1.6968, 55.53)),
    (40.372, 5.33, None),  # 20
    (-141.777, 1.7, (1.83481, 42.71)),
    (95.226, 3.39, None),
    (99.547, 5.56, (1.804, 46.57)),
    (-250.416, 10.03, None),
    (59.528, 7.72, (1.74951, 35.33)),  # 25
    (-105.426, 2.0, (1.8081, 22.76)),
    (107.015, 4.26, None),
    (INF, 2.2, (1.51633, 64.14)),
    (INF, 22.09, None),
    (INF, 44.0, None),  # 30
]


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US10353185B2/embodiment-1")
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
