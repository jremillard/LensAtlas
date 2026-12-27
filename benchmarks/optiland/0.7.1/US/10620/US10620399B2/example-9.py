"""US10620399B2/example-9: zoom lens, 23 elements, 7.98 to 138.11 mm, f/1.86 to 2.46. Optiland
0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 27

POSITIONS = {  # focal length, F-number, d12, d23, d26
    1: (7.98, 1.86, 0.76, 47.38, 5.62),
    2: (63.86, 1.86, 39.97, 3.44, 10.35),
    3: (138.11, 2.46, 45.07, 7.4, 1.29),
}


def rows(d12, d23, d26):
    """Surfaces 1 to 45: radius, thickness, (index, Abbe number)."""
    return [
        (-126.95737, 1.85, (1.8061, 33.27)),  # 1
        (149.63908, 1.86353, None),
        (162.56196, 11.59799, (1.433871, 95.18)),
        (-131.43557, 0.12017, None),
        (1767.38973, 5.79391, (1.433871, 95.18)),  # 5
        (-161.57632, 6.93731, None),
        (143.2552, 6.9798, (1.433871, 95.18)),
        (-501.5328, 0.1202, None),
        (102.71367, 7.30164, (1.63246, 63.77)),
        (-1279.18292, 0.12015, None),  # 10
        (52.36368, 5.2213, (1.695602, 59.05)),
        (90.12596, d12, None),
        (37.28114, 0.80009, (2.001003, 29.13)),
        (12.29686, 5.14881, None),
        (-79.05024, 0.81066, (1.695602, 59.05)),  # 15
        (55.48025, 1.25321, None),
        (-118.87335, 6.29787, (1.808095, 22.76)),
        (-11.60294, 0.89994, (1.860322, 41.97)),
        (139.16815, 0.12024, None),
        (29.45305, 4.40793, (1.557208, 50.7)),  # 20
        (-32.29232, 0.13997, None),
        (-29.68924, 0.91777, (1.695602, 59.05)),
        (-137.49811, d23, None),
        (-26.11338, 2.94239, (1.731334, 29.25)),
        (-16.28232, 0.80762, (1.695602, 59.05)),  # 25
        (-130.41228, d26, None),
        (INF, 1.85032, None),  # 27: stop
        (-375.35251, 3.66853, (1.703851, 42.12)),
        (-38.57852, 0.17412, None),
        (74.45483, 6.6786, (1.51633, 64.14)),  # 30
        (-29.71279, 1.2021, (1.882997, 40.76)),
        (-69.9593, 34.66041, None),
        (234.07781, 4.99625, (1.517417, 52.43)),
        (-40.81314, 0.5, None),
        (40.64186, 5.85957, (1.48749, 70.24)),  # 35
        (-46.57752, 1.20022, (1.8061, 33.27)),
        (34.79196, 1.36577, None),
        (41.96142, 8.4929, (1.496999, 81.54)),
        (-20.659, 1.57625, (1.882997, 40.76)),
        (-136.64621, 1.50826, None),  # 40
        (99.48573, 5.34307, (1.595509, 39.24)),
        (-34.92679, 0.0, None),
        (INF, 33.0, (1.608589, 46.44)),
        (INF, 13.2, (1.516329, 64.05)),
        (INF, 10.40601, None),  # 45
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd):
    lens = Optic("US10620399B2/example-9")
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


def paraxial_focus(lens):
    """Distance from the last surface of the table, for light parallel to the axis."""
    y, u = lens.paraxial.marginal_ray()
    return -value(y[-2]) / value(u[-2])


out = {}
for position, (focal, f_number, *spaces) in POSITIONS.items():
    table = rows(*spaces)
    lens = build(table, focal / f_number)
    out[f"f_{position}"] = value(lens.paraxial.f2())
    # From surface 42, the last one with power, with the plates as thickness / index.
    out[f"bf_{position}"] = paraxial_focus(lens) + (
        sum(t / (glass[0] if glass else 1) for _, t, glass in table[41:-1])
    )
print(json.dumps(out))
