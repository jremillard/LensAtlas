"""US7126761B2/embodiment-1: zoom lens, 8 elements, 74 to 111 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
IMAGE_RADIUS = -240.0
STOP = 17

POSITIONS = {  # focal length, F-number, object distance, d4, d8, d14, d16; F/4 is assumed, no result depends on it
    1: (74.0, 4.0, 49.43, 6.1793, 6.0118, 16.5857, 15.4912),
    2: (83.25, 4.0, 46.397, 3.4688, 17.8272, 13.8438, 12.1612),
    3: (92.5, 4.0, 45.1714, 1.5004, 26.411, 9.246, 11.3692),
    4: (101.75, 4.0, 45.0, 0.1906, 33.2021, 4.5385, 10.7669),
    5: (111.0, 4.0, 45.0, 0.1, 38.498, 0.1, 10.0),
}


def rows(d4, d8, d14, d16):
    """Surfaces 1 to 17: radius, thickness, (index, Abbe number)."""
    return [
        (53.61710222, 5.15352709, (1.751118, 32.0203)),  # 1
        (-55.3882785, 7.45299917, None),
        (-29.4021317, 3.0, (1.744823, 28.0118)),
        (153.3705502, d4, None),
        (38.00839083, 6.03659406, (1.491871, 69.9199)),  # 5
        (-165.678943, 2.20140471, None),
        (60.23046648, 3.0, (1.638997, 34.5361)),
        (29.8716607, d8, None),
        (-60.6051538, 3.0, (1.755201, 27.5795)),
        (168.0378757, 9.16794612, None),  # 10
        (4400.600764, 7.80822089, (1.62041, 60.3236)),
        (-42.2103158, 0.1, None),
        (114.0586817, 6.38130649, (1.724122, 46.4918)),
        (-115.481562, d14, None),
        (-109.0, 3.0, (1.755201, 27.5795)),  # 15
        (-259.447529, d16, None),
        (INF, 240.0, None),  # 17: stop
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, distance=INF):
    lens = Optic("US7126761B2/embodiment-1")
    lens.surfaces.add(index=0, thickness=distance)
    for i, (radius, thickness, glass) in enumerate(table, start=1):
        lens.surfaces.add(
            index=i,
            radius=radius,
            thickness=thickness,
            material=AbbeMaterial(*glass, model="buchdahl") if glass else "air",
            is_stop=i == STOP,
        )
    lens.surfaces.add(index=len(table) + 1, radius=IMAGE_RADIUS)
    lens.set_aperture("EPD", epd)
    lens.fields.set_type("angle")
    lens.fields.add(y=0)
    lens.wavelengths.add(WAVELENGTH, is_primary=True)
    return lens


out = {}
for position, (focal, f_number, distance, *spaces) in POSITIONS.items():
    table = rows(*spaces)
    lens = build(table, focal / f_number, distance=distance)
    out[f"f_{position}"] = value(lens.paraxial.f2())
print(json.dumps(out))
