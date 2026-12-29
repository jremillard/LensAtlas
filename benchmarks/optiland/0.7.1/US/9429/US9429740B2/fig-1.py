"""US9429740B2/fig-1: zoom tube lens system, 11 elements, 82.25 to 806.05 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5461  # um
STOP = 15

POSITIONS = {  # entrance pupil diameter (printed for the strongest magnification), a1, a2, a3, a4, a5
    1: (20.0, 104.97, 26.74, 15.21, 9.72, 32.45),
    2: (20.0, 116.96, 21.56, 34.48, 8.98, 7.2),
    3: (20.0, 74.54, 35.9, 68.44, 7.95, 2.25),
}


def rows(a1, a2, a3, a4, a5):
    """Radius, thickness, index."""
    return [
        (72.338, 5.6, 1.49846),  # 1
        (-39.524, 3.0, 1.56082),
        (-613.122, a1, None),
        (67.313, 6.0, 1.49846),
        (-22.548, 3.0, 1.79196),  # 5
        (-41.269, a2, None),
        (INF, a3, None),
        (-39.524, 3.0, 1.79192),
        (-13.724, 0.1, None),
        (23.376, 3.2, 1.49846),  # 10
        (-8.786, 3.0, 1.91048),
        (150.56, 4.25, None),
        (20.834, 2.3, 1.49846),
        (-14.539, a4, None),
        (INF, a5, None),  # 15
        (-6.541, 2.0, 1.88815),
        (-4.157, 1.5, 1.49846),
        (5.309, 20.19, None),
        (31.395, 3.9, 1.62508),
        (-31.395, 15.62, None),  # 20
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, distance=INF):
    lens = Optic("US9429740B2/fig-1")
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
    out[f"f_{position}"] = value(lens.paraxial.f2())
print(json.dumps(out))
