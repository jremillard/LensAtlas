"""US8482862B2/table-6: microscope zoom lens, 13 elements, 50.4 to 806.4 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 11

POSITIONS = {  # entrance pupil diameter, d5, d10, d11, d16
    1: (3.21224, 1.0096, 56.2825, 64.1268, 1.067),
    2: (11.2729, 43.331, 13.9612, 35.9252, 29.2686),
    3: (19.1681, 56.5269, 0.7653, 0.757, 64.4368),
}


def rows(d5, d10, d11, d16):
    """Radius, thickness, index."""
    return [
        (134.084, 1.0, 1.83481),  # 1
        (53.2279, 2.6938, 1.49782),
        (-335.807, 0.15, None),
        (45.585, 2.45, 1.49782),
        (210.0983, d5, None),  # 5
        (49.1503, 1.0, 1.804),
        (19.4288, 5.255, None),
        (-24.7077, 1.6091, 1.5924),
        (23.994, 5.0, 1.738),
        (-146.792, d10, None),  # 10
        (INF, d11, None),
        (167.1732, 5.0, 1.56907),
        (-126.224, 6.3761, None),
        (71.7975, 5.0, 1.738),
        (30.3223, 2.8264, 1.56907),  # 15
        (-110.342, d16, None),
        (-74.8231, 2.059, 1.749505),
        (-28.1913, 1.0, 1.67),
        (127.0133, 8.0, None),
        (212.0, 3.0, 1.49782),  # 20
        (-65.1, 2.0, 1.57501),
        (-150.0, 2.0, None),
        (INF, 22.0, 1.56883),
        (INF, 183.40294, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd):
    lens = Optic("US8482862B2/table-6")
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
