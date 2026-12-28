"""US12055702B2/example-3: wide-angle lens, 7 elements, 1 mm, f/5.79. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
OBJECT_DISTANCE = 9.6
STOP = 6
EPD = 1 / 5.79

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, 0.3276, (1.83006, 44.99)),  # 1
    (0.8651, 0.367, None),
    (27.0835, 0.9961, (1.66701, 32.36)),
    (-1.1915, 0.8519, (1.91038, 36.96)),
    (-2.6212, 0.2987, None),  # 5
    (INF, 0.0459, None),  # 6: stop
    (26.2128, 0.9961, (1.69474, 48.91)),
    (-1.5419, 0.3932, (1.41999, 70)),
    (-2.6213, 0.1311, None),
    (3.142, 0.7995, (1.54471, 73.12)),  # 10
    (-1.6383, 0.3014, (1.99999, 18.55)),
    (-3.8808, 0.4047, None),
    (INF, 2.8506, (1.5592, 53.92)),
]


def value(x):
    return float(np.ravel(x)[0])


def build(distance=INF):
    lens = Optic("US12055702B2/example-3")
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
