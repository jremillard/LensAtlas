"""US7236305B2/embodiment-1: zoom lens, 31 elements, 10 to 441.1 mm, f/1.8 to 3.1. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 30

POSITIONS = {  # focal length, F-number, d12, d19, d29
    1: (10.0, 1.8, 2.4, 176.2, 3.3),
    2: (441.1, 3.1, 121.4, 0.14, 60.36),
}


def rows(d12, d19, d29):
    """Surfaces 1 to 59: radius, thickness, (index, Abbe number)."""
    return [
        (262.527, 5.5, (1.83932, 37.2)),  # 1
        (148.298, 0.2, None),
        (146.31, 19.47, (1.43496, 95.1)),
        (1711.919, 11.35, None),
        (446.535, 12.04, (1.43496, 95.1)),  # 5
        (-528.168, 0.07, None),
        (-522.929, 5.0, (1.77621, 49.6)),
        (-7601.809, 0.3, None),
        (189.702, 18.57, (1.43496, 95.1)),
        (-890.21, 0.3, None),  # 10
        (149.88, 11.18, (1.49845, 81.6)),
        (393.239, d12, None),
        (521.146, 2.0, (1.77621, 49.6)),
        (53.105, 4.73, None),
        (-148.563, 1.8, (1.77621, 49.6)),  # 15
        (51.373, 6.72, None),
        (-66.261, 1.8, (1.79025, 50)),
        (47.388, 7.8, (1.93306, 21.3)),
        (-366.607, d19, None),
        (633.05, 6.36, (1.43985, 95)),  # 20
        (-113.045, 0.3, None),
        (201.15, 2.5, (1.65223, 33.8)),
        (53.11, 13.6, (1.59143, 61.2)),
        (-155.23, 0.2, None),
        (131.701, 13.0, (1.62032, 63.4)),  # 25
        (-75.433, 2.5, (1.85501, 23.9)),
        (-155.034, 0.2, None),
        (95.626, 4.25, (1.48915, 70.2)),
        (293.766, d29, None),
        (INF, 3.29, None),  # 30: stop
        (-98.009, 1.8, (1.88814, 40.8)),
        (42.998, 0.2, None),
        (30.611, 9.58, (1.74618, 28.3)),
        (-32.609, 1.8, (1.88814, 40.8)),
        (96.858, 5.77, None),  # 35
        (-26.878, 2.0, (1.88815, 40.8)),
        (-574.216, 3.71, None),
        (-49.162, 5.79, (1.62409, 36.3)),
        (-22.698, 0.99, None),
        (INF, 33.46, (1.83945, 42.7)),  # 40
        (INF, 3.76, None),
        (-113.558, 1.5, (1.88815, 40.8)),
        (35.799, 9.2, (1.60718, 38)),
        (-87.295, 0.2, None),
        (64.679, 20.64, (1.65222, 33.8)),  # 45
        (-353.298, 2.7, None),
        (145.503, 5.4, (1.88815, 40.8)),
        (47.174, 10.78, (1.48915, 70.2)),
        (-44.963, 0.15, None),
        (153.237, 5.56, (1.52033, 58.9)),  # 50
        (-61.567, 2.07, (1.88815, 40.8)),
        (169.711, 0.14, None),
        (42.28, 8.2, (1.51825, 64.1)),
        (-61.758, 0.2, None),
        (58.734, 6.47, (1.51825, 64.1)),  # 55
        (-41.945, 3.52, (1.88815, 40.8)),
        (82.493, 5.0, None),
        (INF, 50.0, (1.51825, 64.2)),
        (INF, 8.293857, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd):
    lens = Optic("US7236305B2/embodiment-1")
    lens.surfaces.add(index=0, thickness=INF)
    for i, (radius, thickness, glass) in enumerate(table, start=1):
        lens.surfaces.add(
            index=i,
            radius=radius,
            thickness=thickness,
            material=AbbeMaterial(*glass, model="buchdahl") if glass else "air",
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
