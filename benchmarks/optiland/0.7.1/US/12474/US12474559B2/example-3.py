"""US12474559B2/example-3: microscope objective, 16 elements, 10 mm, NA 1. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1  # not given in the patent

POSITIONS = {  # entrance pupil diameter, d16
    1: (20.0, 1.75),
    2: (20.0, 1.8),
    3: (20.0, 1.851),
}


def rows(d16):
    """Radius, thickness, index."""
    return [
        (17.0332, 4.5, 1.90265),  # 1
        (73.7506, 2.0, 1.517417),
        (10.3253, 8.8, None),
        (-12.1997, 1.5, 1.673),
        (-68.9365, 4.3, 1.49782),  # 5
        (-13.0672, 0.2, None),
        (42.7005, 5.3, 1.433852),
        (-12.5824, 1.0, 1.816),
        (-200.0, d16, None),
        (94.0194, 2.3, 1.456),  # 10
        (-73.2814, 0.2, None),
        (44.6855, 5.5, 1.43425),
        (-15.8237, 1.2, 1.552981),
        (27.2959, 5.0, 1.49782),
        (-28.123, 0.2, None),  # 15
        (14076.0352, 1.0, 1.552981),
        (20.2957, 5.15, 1.49782),
        (-32.7855, 0.2, None),
        (16.2567, 3.6, 1.56907),
        (139.9761, 0.2, None),  # 20
        (9.2937, 3.0, 1.49782),
        (15.7704, 0.2, None),
        (6.6973, 5.1, 2.07141),
        (1.6917, 0.8, 1.458504),
        (INF, 0.68135, None),  # 25
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd):
    lens = Optic("US12474559B2/example-3")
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
    if position == 2:  # the only setting with a printed focal length
        out[f"f_{position}"] = value(build(rows(*spaces), epd).paraxial.f2())
print(json.dumps(out))
