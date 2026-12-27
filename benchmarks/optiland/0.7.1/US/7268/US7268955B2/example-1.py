"""US7268955B2/example-1: zoom lens, 21 elements, 35.5 to 98.5 mm, f/2.04. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 19

POSITIONS = {  # focal length, F-number, d9, d18, d25, d32, d40
    1: (35.5, 2.04, 1.0, 38.2695, 1.52459, 7.68136, 40.08505),
    2: (59.2, 2.04, 16.45402, 16.96303, 3.78217, 5.42378, 45.92751),
    3: (98.5, 2.04, 33.0783, 1.5, 7.69904, 1.5069, 44.74918),
}


def rows(d9, d18, d25, d32, d40):
    """Surfaces 1 to 42: radius, thickness, (index, Abbe number)."""
    return [
        (820.7951, 4.5, (1.51633, 64.14)),  # 1
        (75.564, 5.1817, None),
        (166.5114, 7.5, (1.60311, 60.64)),
        (-1183.3605, 9.67591, None),
        (224.0176, 8.2, (1.6779, 55.34)),  # 5
        (-125.0, 4.0, (1.76182, 26.52)),
        (1126.5845, 7.69638, None),
        (72.0082, 10.0679, (1.497, 81.54)),
        (-229.4539, d9, None),
        (117.0783, 2.4, (1.51633, 64.14)),  # 10
        (31.789, 6.3162, None),
        (-171.8247, 2.2, (1.48749, 70.23)),
        (49.6003, 6.5353, (1.80518, 25.42)),
        (-78.7899, 0.7739, None),
        (-138.0585, 2.0, (1.58313, 59.38)),  # 15
        (60.3472, 6.1954, None),
        (-34.0638, 2.0, (1.69895, 30.13)),
        (-153.1042, d18, None),
        (INF, 1.5, None),  # 19: stop
        (91.9439, 5.517, (1.72916, 54.68)),  # 20
        (-158.8693, 0.2, None),
        (40.7629, 8.1245, (1.497, 81.54)),
        (-55.9655, 1.5463, None),
        (-51.1967, 2.1, (1.7495, 35.28)),
        (-116.6645, d25, None),  # 25
        (-109.2818, 1.9, (1.62004, 36.26)),
        (50.872, 7.9093, None),
        (-24.0531, 2.1, (1.62004, 36.26)),
        (-188.1345, 4.8, (1.80518, 25.42)),
        (-44.5403, 0.2, None),  # 30
        (-166.3752, 5.9092, (1.43875, 94.93)),
        (-32.9776, d32, None),
        (504.4982, 5.8182, (1.497, 81.54)),
        (-58.8559, 0.2, None),
        (105.0, 4.8, (1.48749, 70.23)),  # 35
        (-105.0, 2.9316, None),
        (-47.2291, 2.5, (1.801, 34.97)),
        (650.4356, 0.2, None),
        (60.9814, 4.6, (1.72916, 54.68)),
        (INF, d40, None),  # 40
        (INF, 4.5, (1.51633, 64.14)),
        (INF, 1.0, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd):
    lens = Optic("US7268955B2/example-1")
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
