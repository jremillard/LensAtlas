"""US12055702B2/example-4: wide-angle lens, 7 elements, 1 mm, f/5.73. Optiland 0.7.1.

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
EPD = 1 / 5.73

ROWS = [  # radius, thickness, (index, Abbe number)
    (96.9417, 0.4293, (1.87627, 40.37)),  # 1
    (0.8527, 0.367, None),
    (-8.8396, 0.9832, (1.83769, 23.12)),
    (-1.3849, 0.9971, (1.92326, 35.67)),
    (-2.0269, 0.277, None),  # 5
    (INF, 0.0485, None),  # 6: stop
    (-51.6758, 0.8447, (1.64553, 59.22)),
    (-1.7311, 0.5539, (2.01162, 26.37)),
    (-2.3964, 0.1385, None),
    (4.6969, 0.3462, (2.02196, 25.69)),  # 10
    (1.5388, 1.2325, (1.6094, 63.17)),
    (-2.5645, 0.427, None),
    (INF, 3.0121, (1.5592, 53.92)),
]


def value(x):
    return float(np.ravel(x)[0])


def build(distance=INF):
    lens = Optic("US12055702B2/example-4")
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
