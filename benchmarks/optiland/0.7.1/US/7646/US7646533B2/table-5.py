"""US7646533B2/table-5: catadioptric microscope objective, 11 elements, 3.5828 mm, NA 0.97. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.266  # um
STOP = 1
EPD = 6.9506

ROWS = [  # radius, thickness, index
    (INF, 30.49, None),  # 1: stop
    (106.552, 3.5, 1.499683),
    (-18.789, 57.934, None),
    (65.271, 4.0, 1.499683),
    (-16.919, 10.02, None),  # 5
    (15.6, 3.2, 1.499683),
    (5.663, 2.0, None),
    (18.878, 4.0, 1.499683),
    (-47.873, 16.949, None),
    (43.167, 5.0, 1.499683),  # 10
    (-7.278, 1.555, None),
    (7.208, 11.03, 1.499683),
    (-7.494, 1.144, None),
    (INF, 11.0, None),
    (-45.955, 9.963, 1.499683),  # 15
    (-40.125, 9.573, None),
    (-150.981, -9.573, "mirror"),
    (-40.125, -9.963, 1.499683),
    (-45.955, -11.0, None),
    (47.474, 11.0, "mirror"),  # 20
    (-45.955, 9.963, 1.499683),
    (-40.125, 9.573, None),
    (INF, 3.735, None),
    (INF, 16.129, None),
    (-267.813, 3.968, 1.499683),  # 25
    (-687.224, -3.968, "mirror"),
    (-267.813, -16.129, None),
    (24.383, 16.129, "mirror"),
    (-267.813, 3.968, 1.499683),
    (-687.224, 0.3, None),  # 30
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, distance=INF):
    lens = Optic("US7646533B2/table-5")
    lens.surfaces.add(index=0, thickness=distance)
    for i, (radius, thickness, index) in enumerate(table, start=1):
        if index == "mirror":
            material = "mirror"
        else:
            material = IdealMaterial(index) if index else "air"
        lens.surfaces.add(
            index=i,
            radius=radius,
            thickness=thickness,
            material=material,
            is_stop=i == STOP,
        )
    lens.surfaces.add(index=len(table) + 1)
    lens.set_aperture("EPD", epd)
    lens.fields.set_type("angle")
    lens.fields.add(y=0)
    lens.wavelengths.add(WAVELENGTH, is_primary=True)
    return lens


def paraxial_focus(lens):
    """From the last surface before the image plane."""
    y, u = lens.paraxial.marginal_ray()
    return -value(y[-2]) / value(u[-2])


lens = build(ROWS, EPD)
out = {}
out["bf"] = abs(paraxial_focus(lens))
print(json.dumps(out))
