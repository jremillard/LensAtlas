"""US11194150B2/example-2: wide-angle lens, 5 elements, 0.717 mm, f/4.85. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
OBJECT_DISTANCE = 8.0
STOP = 5
EPD = 0.717 / 4.85

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, 0.4124, (1.88299, 40.78)),  # 1
    (0.5, 0.2376, None),
    (INF, 0.4769, (2.001, 29.13)),
    (INF, 0.035, None),
    (INF, 0.0, None),  # 5: stop
    (INF, 0.667, (1.6393, 44.87)),
    (-0.832, 0.2015, None),
    (10.216, 0.5143, (1.43875, 94.66)),
    (-1.304, 0.2313, None),
    (3.125, 0.7137, (1.497, 81.54)),  # 10
    (-0.953, 0.25, (1.92286, 18.9)),
    (-2.382, 0.4326, None),
    (INF, 0.7, (2.001, 29.13)),
    (INF, 0.35, (1.51633, 64.06)),
    (INF, 0.0, None),  # 15
]


def value(x):
    return float(np.ravel(x)[0])


def build(distance=INF):
    lens = Optic("US11194150B2/example-2")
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
# From surface 12, the last one with power, with the plates as thickness / index.
out["bf"] = paraxial_focus(build()) + (
    sum(t / (glass[0] if glass else 1) for _, t, glass in ROWS[11:-1])
)
print(json.dumps(out))
