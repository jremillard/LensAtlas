"""US12372772B2/example-5: wide-angle lens, 6 elements, 0.886 mm, f/8.78. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
OBJECT_DISTANCE = 11.192
STOP = 8
EPD = 0.886 / 8.78

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, 0.35, (1.88299, 40.78)),  # 1
    (0.9622, 0.3873, None),
    (INF, 0.35, (1.48749, 70.24)),
    (INF, 0.035, None),
    (INF, 0.3, (1.88299, 40.78)),  # 5
    (1.0228, 0.9356, (1.68893, 31.07)),
    (-1.5544, 0.5732, None),
    (INF, 0.035, None),  # 8: stop
    (INF, 0.7723, (1.43875, 94.66)),
    (-1.0783, 0.1, None),  # 10
    (-3.2415, 0.647, (1.59522, 67.73)),
    (-0.6935, 0.3, (2.00069, 25.46)),
    (-1.2093, 0.3974, None),
    (INF, 1.25, (1.55919, 53.9)),
    (INF, 1.25, (1.55919, 53.9)),  # 15
    (INF, 0.4, (1.47144, 65.41)),
    (INF, 0.0142, None),
]


def value(x):
    return float(np.ravel(x)[0])


def build(distance=INF):
    lens = Optic("US12372772B2/example-5")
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
# From surface 13, the last one with power, with the plates as thickness / index.
out["bf"] = paraxial_focus(build()) + (
    sum(t / (glass[0] if glass else 1) for _, t, glass in ROWS[12:-1])
)
print(json.dumps(out))
