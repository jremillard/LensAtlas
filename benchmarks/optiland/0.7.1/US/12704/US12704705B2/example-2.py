"""US12704705B2/example-2: microscope objective, 16 elements, 3 mm, NA 1.25. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1  # not given here

POSITIONS = {  # entrance pupil diameter, d5, d8, d15, d26, d27
    1: (7.5294, 2.5, 3.0, 1.0, 0.4962, 1.5),
    2: (7.5295, 1.5, 4.0, 1.0, 0.4964, 1.5),
    3: (7.5198, 2.0, 3.5, 1.07, 0.4766, 1.52),
}


def rows(d5, d8, d15, d26, d27):
    """Radius, thickness, index."""
    return [
        (7.036377, 4.0, 1.808095),  # 1
        (18.73297, 1.2, 1.882997),
        (3.811779, d5, None),
        (INF, 1.0, 1.740999),
        (-50.0, 1.0, 1.740769),  # 5
        (INF, d8, None),
        (-5.539968, 1.2, 1.613397),
        (10.092859, 6.0, 1.59522),
        (-7.156434, 0.3, None),
        (327.493179, 4.0, 1.433849),  # 10
        (-7.854974, 1.2, 1.613397),
        (9.616101, 5.0, 1.433849),
        (-22.499656, d15, None),
        (13.49209, 6.0, 1.433849),
        (-15.888563, 1.2, 1.654115),  # 15
        (11.224524, 6.0, 1.59522),
        (-46.482324, 0.3, None),
        (19.625396, 3.0, 1.772499),
        (80.672096, 0.3, None),
        (9.862183, 3.0, 1.882997),  # 20
        (17.250345, 0.3, None),
        (5.775999, 4.0, 1.882997),
        (10.777172, 0.6084, 1.45846),
        (INF, d26, 1.43906),
        (INF, d27, 1.59048),  # 25
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, distance=INF):
    lens = Optic("US12704705B2/example-2")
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


out = {}
for position, (epd, *spaces) in POSITIONS.items():
    lens = build(rows(*spaces), epd)
    if position in (1,):  # printed only there
        out[f"f_{position}"] = value(lens.paraxial.f2())
print(json.dumps(out))
