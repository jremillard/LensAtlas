"""US12055702B2/example-6: wide-angle lens, 7 elements, 1 mm, f/5.73. Optiland 0.7.1.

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
    (INF, 0.4293, (2.0509, 26.94)),  # 1
    (0.8651, 0.3462, None),
    (-63.6381, 0.4847, (2.00001, 27.35)),
    (3.1984, 1.0108, (2, 20.69)),
    (-1.7738, 0.277, None),  # 5
    (INF, 0.0485, None),  # 6: stop
    (-13.847, 0.4154, (1.83613, 33.79)),
    (1.6626, 0.9831, (1.57676, 68.19)),
    (-1.6291, 0.1385, None),
    (12.6805, 0.3462, (2.02973, 25.03)),  # 10
    (1.7169, 0.8446, (1.71702, 55.65)),
    (-2.2287, 0.4402, None),
    (INF, 3.0118, (1.5592, 53.92)),
]


def value(x):
    return float(np.ravel(x)[0])


def build(distance=INF):
    lens = Optic("US12055702B2/example-6")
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
