"""US7158315B2/table-2: zoom lens, 17 elements, 71.4 to 294 mm, f/3.92 to 5.79. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 13

POSITIONS = {  # focal length, F-number, d5, d12, d20, d31
    1: (71.4, 3.92, 1.60134, 26.58593, 14.32441, 40.00106),
    2: (135.2, 4.34, 30.08411, 16.4387, 14.04027, 48.12778),
    3: (294.0, 5.79, 44.43064, 1.0, 14.43188, 75.0015),
}


def rows(d5, d12, d20, d31):
    """Surfaces 1 to 31: radius, thickness, (index, Abbe number)."""
    return [
        (393.7797, 3.4666, (1.51633, 64.14)),  # 1
        (-393.7797, 13.53509, None),
        (72.1379, 1.8, (1.72825, 28.46)),
        (48.5919, 9.3212, (1.496999, 81.54)),
        (-673.552, d5, None),  # 5
        (-371.5827, 1.4, (1.804, 46.57)),
        (57.6115, 3.0775, None),
        (-66.8503, 1.4, (1.743198, 49.34)),
        (39.7971, 4.4329, (1.84666, 23.78)),
        (-120.0368, 1.3565, None),  # 10
        (-48.2268, 1.4, (1.804, 46.57)),
        (-623.8156, d12, None),
        (INF, 1.0, None),  # 13: stop
        (171.06, 4.2202, (1.639999, 60.08)),
        (-51.8912, 0.2, None),  # 15
        (53.6971, 5.9454, (1.496999, 81.54)),
        (-42.4415, 1.4, (1.800999, 34.97)),
        (798.2716, 0.2, None),
        (34.9966, 3.3788, (1.58913, 61.13)),
        (91.1723, d20, None),  # 20
        (224.4236, 1.4, (1.84666, 23.78)),
        (39.7038, 3.2867, (1.522494, 59.84)),
        (-225.6684, 6.3172, None),
        (337.2025, 3.1647, (1.740769, 27.79)),
        (-33.6532, 0.2, None),  # 25
        (-34.9705, 1.4, (1.804, 46.57)),
        (41.8882, 3.6016, None),
        (48.8184, 3.6441, (1.647689, 33.79)),
        (-72.7425, 10.5386, None),
        (-22.2604, 1.4, (1.804, 46.57)),  # 30
        (-42.1654, d31, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd):
    lens = Optic("US7158315B2/table-2")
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
