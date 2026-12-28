"""US9766443B2/fig-5: surgical microscope variable objective, 5 elements, 261.48 to 358.74 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5461  # um
STOP = 1  # not given here

POSITIONS = {  # entrance pupil diameter, d5, d8
    1: (13.074, 13.0, 199.2),
    2: (17.937, 2.0, 316.09),
}


def rows(d5, d8):
    """Radius, thickness, index."""
    return [
        (87.5, 4.0, 1.4349),  # 1
        (-215.0, 0.2, None),
        (90.5, 4.5, 1.4349),
        (-128.0, 2.0, 1.8017),
        (-470.0, d5, None),  # 5
        (-470.0, 2.0, 1.5001),
        (37.0, 2.8, 1.8017),
        (49.6, d8, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, distance=INF):
    lens = Optic("US9766443B2/fig-5")
    lens.surfaces.add(index=0, thickness=distance)
    for i, (radius, thickness, index) in enumerate(table, start=1):
        lens.surfaces.add(
            index=i,
            radius=radius,
            thickness=thickness,
            material=IdealMaterial(index) if index else "air",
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


out = {}
for position, (epd, *spaces) in POSITIONS.items():
    lens = build(rows(*spaces), epd)
    out[f"bf_{position}"] = paraxial_focus(lens)
print(json.dumps(out))
