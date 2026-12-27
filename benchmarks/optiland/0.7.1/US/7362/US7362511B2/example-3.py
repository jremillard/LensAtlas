"""US7362511B2/example-3: zoom lens, 12 elements, 160 to 400 mm, f/10. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1  # not given in the patent

POSITIONS = {  # focal length, F-number, d7, d12, d17
    1: (160.0, 10.0, 7.93531, 26.78329, 23.30197),
    2: (250.0, 10.0, 31.71283, 18.89774, 7.41),
    3: (400.0, 10.0, 47.12635, 5.88585, 5.00838),
}


def rows(d7, d12, d17):
    """Surfaces 1 to 21: radius, thickness, index."""
    return [
        (150.0, 1.0, None),  # 1: stop
        (144.041, 4.5, 1.56907),
        (-75.627, 2.5, 1.7495),
        (-160.021, 53.0, None),
        (38.488, 4.0, 1.734),  # 5
        (110.92, 3.0, 1.67003),
        (30.32, d7, None),
        (-54.218, 4.0, 1.84666),
        (-19.0995, 1.6, 1.7725),
        (100.069, 1.6, None),  # 10
        (-42.821, 1.6, 1.7725),
        (-157.1661, d12, None),
        (6579.0, 5.5, 1.49782),
        (-47.914, 0.5, None),
        (336.83, 6.5, 1.49782),  # 15
        (-42.799, 3.0, 1.79504),
        (-93.294, d17, None),
        (104.482, 5.0, 1.49782),
        (-196.418, 27.5, None),
        (-104.482, 3.0, 1.5168),  # 20
        (-154.71, 113.1033, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd):
    lens = Optic("US7362511B2/example-3")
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
