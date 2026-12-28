"""US11402621B2/example-6: camera lens, 7 elements, 1 mm, f/5.02. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
OBJECT_DISTANCE = 22.0
STOP = 10
EPD = 1 / 5.02

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, 0.2193, (1.768, 71.7)),  # 1
    (INF, 0.1754, None),
    (5.0747, 0.2719, (2.001, 29.13)),
    (1.0965, 0.2643, None),
    (6.7932, 0.2632, (2.001, 29.13)),  # 5
    (1.8667, 0.1316, None),
    (INF, 1.0527, (1.90265, 35.72)),
    (-1.1439, 0.8685, (1.5186, 69.89)),
    (-3.1334, 0.8772, None),
    (INF, 0.0307, None),  # 10: stop
    (INF, 2.5439, (1.43875, 94.66)),
    (-1.6676, 0.1404, None),
    (2.4422, 0.8685, (1.62041, 60.29)),
    (-1.5948, 0.2895, (2.00069, 25.46)),
    (-7.7774, 0.4298, None),  # 15
    (INF, 2.1492, (1.5592, 53.92)),
    (INF, 0.0, None),
]


def value(x):
    return float(np.ravel(x)[0])


def build(distance=INF):
    lens = Optic("US11402621B2/example-6")
    lens.surfaces.add(index=0, thickness=distance)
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
    return lens


def paraxial_focus(lens):
    """Distance from the last surface of the table, for light parallel to the axis."""
    y, u = lens.paraxial.marginal_ray()
    return -value(y[-2]) / value(u[-2])


lens = build(distance=OBJECT_DISTANCE)
out = {"f": value(lens.paraxial.f2())}
# From surface 15, the last one with power, with the plates as thickness / index.
out["bf"] = paraxial_focus(build()) + (
    sum(t / (glass[0] if glass else 1) for _, t, glass in ROWS[14:-1])
)
print(json.dumps(out))
