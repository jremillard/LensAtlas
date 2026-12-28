"""US9958660B2/table-3: microscope relay lens, 14 elements. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1  # not given in the patent

POSITIONS = {  # entrance pupil diameter, object distance, d12, d17, d19
    1: (1.0, 63.278, 3.403, 15.855, 38.414),
    2: (1.0, 75.3, 12.115, 10.392, 23.143),
    3: (1.0, 60.363, 48.585, 2.76, 9.241),
}


def rows(d12, d17, d19):
    """Radius, thickness, index."""
    return [
        (89.031, 3.0, 1.755),  # 1
        (29.158, 9.0, 1.59522),
        (-48.065, 1.0, None),
        (49.109, 6.0, 1.59522),
        (-294.811, 3.0, 1.8081),  # 5
        (113.791, d19, None),
        (27.256, 4.0, 1.48749),
        (249.961, d17, None),
        (-98.85, 3.5, 1.70154),
        (-13.404, 1.4, 1.51633),  # 10
        (29.071, 1.953, None),
        (-15.605, 1.4, 1.48749),
        (23.037, d12, None),
        (50.476, 2.5, 1.8),
        (18.521, 6.5, 1.43875),  # 15
        (-28.342, 0.4, None),
        (24.876, 5.5, 1.59522),
        (-78.025, 30.921, None),
        (INF, 25.8, None),
        (-17.152, 3.8, 1.7725),  # 20
        (-81.428, 6.8, 1.59522),
        (-23.036, 1.0, None),
        (455.213, 5.2, 1.497),
        (-91.042, -57.132, None),
        (INF, 0.0, None),  # 25
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, distance):
    lens = Optic("US9958660B2/table-3")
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
for position, (epd, distance, *spaces) in POSITIONS.items():
    lens = build(rows(*spaces), epd, distance)
    out[f"m_{position}"] = abs(value(lens.paraxial.magnification()))
print(json.dumps(out))
