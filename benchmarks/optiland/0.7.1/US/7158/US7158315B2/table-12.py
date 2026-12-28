"""US7158315B2/table-12: zoom lens, 17 elements, 71.4 to 294 mm, f/4.11 to 5.8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 13

POSITIONS = {  # focal length, F-number, d5, d12, d30
    1: (71.4, 4.11, 2.0, 25.89044, 54.454948),
    2: (134.9, 4.34, 33.03379, 16.7444, 59.346006),
    3: (294.0, 5.8, 46.59044, 2.0, 88.755634),
}


def rows(d5, d12, d30):
    """Surfaces 1 to 30: radius, thickness, (index, Abbe number)."""
    return [
        (470.204, 3.4304, (1.51633, 64.14)),  # 1
        (-470.204, 14.05307, None),
        (66.8958, 2.5, (1.761821, 26.52)),
        (45.5528, 9.0276, (1.48749, 70.23)),
        (-449.7939, d5, None),  # 5
        (-402.2639, 1.4, (1.772499, 49.6)),
        (87.3056, 1.8292, None),
        (-109.2528, 1.4, (1.772499, 49.6)),
        (27.2177, 4.2493, (1.84666, 23.78)),
        (238.8473, 2.0018, None),  # 10
        (-54.2941, 1.4, (1.772499, 49.6)),
        (405.9871, d12, None),
        (INF, 1.0, None),  # 13: stop
        (202.2803, 3.3407, (1.733997, 51.47)),
        (-69.7514, 0.2, None),  # 15
        (49.4756, 6.2066, (1.496999, 81.54)),
        (-36.3641, 1.4, (1.800999, 34.97)),
        (417.1479, 0.2, None),
        (30.2273, 4.0221, (1.603112, 60.64)),
        (106.7084, 4.7396, None),  # 20
        (66.4249, 1.3, (1.84666, 23.78)),
        (38.1999, 4.3369, (1.48749, 70.23)),
        (-91.4989, 3.0, None),
        (195.2029, 2.8722, (1.805181, 25.42)),
        (-40.8879, 1.2, (1.804398, 39.58)),  # 25
        (39.1832, 12.6471, None),
        (71.7192, 2.3982, (1.688931, 31.07)),
        (-76.4137, 1.3004, None),
        (-21.7636, 1.2, (1.772499, 49.6)),
        (-61.3686, d30, None),  # 30
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd):
    lens = Optic("US7158315B2/table-12")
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
