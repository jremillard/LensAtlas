"""US12704702B2/embodiment-6: zoom lens, 23 elements, 185 to 582 mm, f/5.15 to 6.48. Optiland
0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 20

POSITIONS = {  # focal length, F-number, d5, d10, d12, d26, d31, d34, d38
    1: (185.0, 5.15, 10.53, 44.08, 51.92, 3.28, 4.67, 4.82, 18.43),
    2: (300.0, 5.7, 27.85, 26.76, 32.56, 2.17, 6.48, 3.94, 37.97),
    3: (582.0, 6.48, 47.53, 7.08, 1.4, 1.72, 2.1, 17.83, 60.08),
}


def rows(d5, d10, d12, d26, d31, d34, d38):
    """Surfaces 1 to 42: radius, thickness, (index, Abbe number)."""
    return [
        (185.136, 10.53, (1.48749, 70.2)),  # 1
        (-468.666, 11.5, None),
        (135.136, 9.87, (1.43387, 95.1)),
        (-1482.456, 2.0, (1.738, 32.3)),
        (678.705, d5, None),  # 5
        (92.605, 1.65, (1.72916, 54.7)),
        (72.502, 6.83, None),
        (-214.838, 1.65, (1.72916, 54.7)),
        (65.101, 5.45, (1.84666, 23.8)),
        (200.453, d10, None),  # 10
        (-134.322, 1.8, (1.90366, 31.3)),
        (564.979, d12, None),
        (113.99, 7.71, (1.497, 81.5)),
        (-141.886, 0.15, None),
        (82.813, 7.03, (1.497, 81.5)),  # 15
        (-447.028, 0.2, None),
        (55.599, 9.22, (1.497, 81.5)),
        (-176.696, 1.5, (1.83481, 42.7)),
        (115.041, 4.92, None),
        (INF, 20.19, None),  # 20: stop
        (78.019, 6.51, (1.85478, 24.8)),
        (-47.199, 1.4, (2.001, 29.1)),
        (33.91, 4.96, None),
        (50.532, 1.4, (2.00069, 25.5)),
        (31.163, 5.54, (1.673, 38.3)),  # 25
        (-644.614, d26, None),
        (41.737, 6.53, (1.6134, 44.3)),
        (-54.673, 0.2, None),
        (-122.333, 1.2, (1.804, 46.5)),
        (30.744, 3.56, (1.72047, 34.7)),  # 30
        (151.153, d31, None),
        (165.525, 1.58, (1.717, 47.9)),
        (-479.514, 1.2, (1.59282, 68.6)),
        (36.614, d34, None),
        (502.145, 2.05, (1.66565, 35.6)),  # 35
        (-56.738, 5.63, None),
        (-42.218, 1.3, (1.816, 46.6)),
        (59.727, d38, None),
        (-400.292, 4.5, (1.738, 32.3)),
        (-67.0, 40.4, None),  # 40
        (INF, 1.3, (1.544, 66.3)),
        (INF, 0.8, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd):
    lens = Optic("US12704702B2/embodiment-6")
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
    # From surface 40, the last one with power, with the plates as thickness / index.
    out[f"bf_{position}"] = paraxial_focus(lens) + (
        sum(t / (glass[0] if glass else 1) for _, t, glass in table[39:-1])
    )
print(json.dumps(out))
