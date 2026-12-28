"""US11402621B2/example-3: camera lens, 8 elements, 1 mm, f/5.01. Optiland 0.7.1.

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
EPD = 1 / 5.01

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, 0.2249, (1.768, 71.7)),  # 1
    (INF, 0.1799, None),
    (3.1536, 0.2788, (2.001, 29.13)),
    (1.1244, 0.2432, None),
    (7.7077, 0.2788, (2.001, 29.13)),  # 5
    (1.4338, 0.1529, None),
    (INF, 0.9894, (2.001, 29.13)),
    (-1.4338, 0.7466, (1.56384, 60.67)),
    (-1.8385, 0.6836, None),
    (INF, 0.0315, None),  # 10: stop
    (INF, 1.1693, (1.88299, 40.78)),
    (1.6353, 1.3402, (1.5186, 69.89)),
    (-1.4338, 0.0899, None),
    (3.3866, 0.8995, (1.62041, 60.29)),
    (-1.6353, 0.2878, (2.00069, 25.46)),  # 15
    (-3.6006, 0.4028, None),
    (INF, 2.2937, (1.5592, 53.92)),
    (INF, 0.0, None),
]


def value(x):
    return float(np.ravel(x)[0])


def build(distance=INF):
    lens = Optic("US11402621B2/example-3")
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
# From surface 16, the last one with power, with the plates as thickness / index.
out["bf"] = paraxial_focus(build()) + (
    sum(t / (glass[0] if glass else 1) for _, t, glass in ROWS[15:-1])
)
print(json.dumps(out))
