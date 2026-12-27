"""US7362511B2/example-2: zoom lens, 12 elements, 160 to 400 mm, f/10. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1  # not given in the patent

POSITIONS = {  # focal length, F-number, d9, d14, d19
    1: (160.0, 10.0, 7.99422, 22.28842, 50.69339),
    2: (250.0, 10.0, 45.88377, 16.18228, 18.90998),
    3: (400.0, 10.0, 70.94166, 6.0235, 4.01087),
}


def rows(d9, d14, d19):
    """Surfaces 1 to 23: radius, thickness, index."""
    return [
        (150.0, 1.0, None),  # 1: stop
        (144.041, 5.0, 1.56907),
        (-75.914, 2.0, 1.749501),
        (-160.0, 5.0, None),
        (INF, 20.0, 1.568829),  # 5
        (INF, 33.0, None),
        (93.8169, 4.0, 1.670029),
        (-69.4133, 3.0, 1.733997),
        (73.5007, d9, None),
        (-157.2904, 4.5, 1.755199),  # 10
        (-21.7924, 1.6, 1.696797),
        (64.5076, 2.0, None),
        (-50.3485, 1.6, 1.696797),
        (308.8663, d14, None),
        (-159.219, 4.5, 1.620411),  # 15
        (-49.5195, 0.5, None),
        (71.2121, 8.0, 1.56907),
        (-45.5487, 3.0, 1.79504),
        (-388.5613, d19, None),
        (140.9733, 6.0, 1.56907),  # 20
        (-99.0712, 27.0, None),
        (-58.3631, 3.0, 1.5168),
        (-111.1167, 105.3382, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd):
    lens = Optic("US7362511B2/example-2")
    lens.surfaces.add(index=0, thickness=INF)
    for i, (radius, thickness, glass) in enumerate(table, start=1):
        lens.surfaces.add(
            index=i,
            radius=radius,
            thickness=thickness,
            material=IdealMaterial(glass) if glass else "air",
            is_stop=i == STOP,
        )
    lens.surfaces.add(index=len(table) + 1)
    lens.set_aperture("EPD", epd)
    lens.fields.set_type("angle")
    lens.fields.add(y=0)
    lens.wavelengths.add(WAVELENGTH, is_primary=True)
    return lens


out = {}
for position, (focal, f_number, *spaces) in POSITIONS.items():
    table = rows(*spaces)
    lens = build(table, focal / f_number)
    out[f"f_{position}"] = value(lens.paraxial.f2())
print(json.dumps(out))
