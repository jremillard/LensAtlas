"""US12055702B2/example-8: wide-angle lens, 7 elements, 1 mm, f/5.77. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
OBJECT_DISTANCE = 10.0
STOP = 6
EPD = 1 / 5.77

ROWS = [  # radius, thickness, (index, Abbe number)
    (96.295, 0.4952, (1.73921, 54.08)),  # 1
    (0.7512, 0.4815, None),
    (17.3603, 0.619, (2.00001, 23.92)),
    (1.7195, 1.1143, (1.63, 35)),
    (-1.3756, 0.2063, None),  # 5
    (INF, 0.0481, None),  # 6: stop
    (-9.3206, 0.7016, (2.00001, 15)),
    (-2.3136, 0.8254, (2.05001, 20.9)),
    (-3.2882, 0.1376, None),
    (3.9395, 0.3439, (2.05, 12.5)),  # 10
    (1.6879, 1.0455, (1.5925, 65.77)),
    (-3.0623, 0.43, None),
    (INF, 2.992, (1.5592, 53.92)),
]


def value(x):
    return float(np.ravel(x)[0])


def build(distance=INF):
    lens = Optic("US12055702B2/example-8")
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
