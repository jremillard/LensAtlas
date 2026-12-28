"""US6335833B1/embodiment-5: microscope zoom lens, 14 elements, 63 to 828 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1  # not given in the patent

POSITIONS = {  # entrance pupil diameter, d5, d10, d15
    1: (3.1425, 1.3, 97.462, 2.45),
    2: (10.753, 25.846, 52.794, 22.572),
    3: (41.404, 38.312, 3.236, 59.664),
}


def rows(d5, d10, d15):
    """Radius, thickness, index."""
    return [
        (76.638, 3.1, 1.51633),  # 1
        (-49.553, 1.86, 1.801),
        (-306.191, 0.3, None),
        (107.447, 2.15, 1.497),
        (-107.447, d5, None),  # 5
        (-108.043, 1.84, 1.6779),
        (15.223, 3.76, 1.80518),
        (37.579, 4.4577, None),
        (-97.253, 1.75, 1.72916),
        (48.029, d10, None),  # 10
        (92.536, 2.4, 1.80518),
        (40.598, 2.6, 1.497),
        (-130.354, 0.25, None),
        (66.759, 2.36, 1.58913),
        (-100.135, d15, None),  # 15
        (-169.747, 2.2, 1.6779),
        (29.398, 2.76, 1.72151),
        (69.345, 5.0, None),
        (40.647, 3.0, 1.52249),
        (190.448, 2.097, None),  # 20
        (35.524, 3.5, 1.48749),
        (INF, 2.0, 1.57099),
        (26.819, 27.0, None),
        (INF, 100.0, 1.51633),
        (INF, 28.5, None),  # 25
        (INF, 65.0, 1.56883),
        (INF, 19.6031, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd):
    lens = Optic("US6335833B1/embodiment-5")
    lens.surfaces.add(index=0, thickness=INF)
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


out = {}
for position, (epd, *spaces) in POSITIONS.items():
    out[f"f_{position}"] = value(build(rows(*spaces), epd).paraxial.f2())
print(json.dumps(out))
