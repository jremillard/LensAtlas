"""US12055702B2/example-5: wide-angle lens, 7 elements, 1 mm, f/5.71. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
OBJECT_DISTANCE = 10.1
STOP = 6
EPD = 1 / 5.71

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, 0.4292, (2.001, 29.13)),  # 1
    (0.8666, 0.3461, None),
    (10.1771, 0.4646, (1.99999, 21.5)),
    (2.0746, 0.8445, (1.94779, 17.61)),
    (-1.7349, 0.2769, None),  # 5
    (INF, 0.0762, None),  # 6: stop
    (-13.8444, 0.4154, (2.05001, 20.9)),
    (1.7307, 1.0522, (1.50688, 78.94)),
    (-1.2452, 0.1384, None),
    (16.3244, 0.8445, (1.92967, 35.03)),  # 10
    (-1.7307, 0.3461, (2.05001, 20.9)),
    (-3.4853, 0.4462, None),
    (INF, 3.0114, (1.5592, 53.92)),
]


def value(x):
    return float(np.ravel(x)[0])


def build(distance=INF):
    lens = Optic("US12055702B2/example-5")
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
# From surface 12, with the plates and the glass before the image as thickness / index.
out["bf"] = paraxial_focus(build()) / 1.5592 + sum(thickness for _, thickness, _ in ROWS[11:-1])
print(json.dumps(out))
