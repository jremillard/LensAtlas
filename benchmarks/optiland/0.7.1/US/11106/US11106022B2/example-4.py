"""US11106022B2/example-4: zoom lens, 31 elements, 20.019 to 775.733 mm, f/3.98 to 7.43. Optiland
0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 26

POSITIONS = {  # focal length, F-number, d8, d15, d18, d57
    1: (20.019, 3.98, 4.995, 72.672, 99.143, 0.993654),
    2: (398.965, 4.44, 98.159, 33.551, 45.099, 0.998214),
    3: (775.733, 7.43, 99.006, 72.942, 4.862, 0.994734),
}


def rows(d8, d15, d18, d57):
    """Surfaces 1 to 57: radius, thickness, (index, Abbe number)."""
    return [
        (362.99855, 2.52, (1.51742, 52.43)),  # 1
        (129.66384, 16.529, (1.497, 81.54)),
        (-414.92702, 0.1, None),
        (207.98706, 2.5, (1.7725, 49.6)),
        (78.8893, 17.359, (1.497, 81.54)),  # 5
        (866.47679, 0.1, None),
        (76.32522, 12.609, (1.497, 81.54)),
        (216.12498, d8, None),
        (38.92646, 1.2, (1.673, 38.26)),
        (18.30641, 7.72, None),  # 10
        (-61.40396, 5.336, (1.80518, 25.42)),
        (-21.86559, 1.01, (1.7725, 49.6)),
        (421.0757, 0.2, None),
        (29.56307, 4.301, (1.497, 81.61)),
        (81.23355, d15, None),  # 15
        (-67.3227, 1.01, (1.497, 81.61)),
        (24.74416, 2.054, (1.8515, 40.78)),
        (38.46267, d18, None),
        (192.74324, 3.993, (1.497, 81.61)),
        (-62.31118, 0.1, None),  # 20
        (55.74352, 6.839, (1.497, 81.61)),
        (-36.32119, 1.2, (1.713, 53.87)),
        (1058.69698, 0.1, None),
        (36.62192, 4.854, (1.673, 38.26)),
        (-174.14221, 2.61, None),  # 25
        (INF, 2.5, None),  # 26: stop
        (229.23907, 1.0, (1.883, 40.8)),
        (51.81445, 1.954, None),
        (-127.65723, 1.2, (1.91082, 35.25)),
        (57.58005, 2.533, None),  # 30
        (-50.75251, 1.2, (2.00069, 25.46)),
        (297.64837, 0.1, None),
        (76.14595, 3.26, (1.497, 81.61)),
        (-66.33186, 3.246, None),
        (124.34793, 3.294, (1.497, 81.61)),  # 35
        (-60.52177, 0.1, None),
        (166.84456, 2.038, (1.6727, 32.17)),
        (-286.17452, 0.1, None),
        (60.53073, 2.0, (1.90366, 31.31)),
        (18.00067, 6.01, (1.71736, 29.52)),  # 40
        (-973.71127, 0.1, None),
        (33.59586, 1.572, (1.497, 81.61)),
        (37.65328, 20.0, None),
        (-51.83389, 0.6, (1.7725, 49.6)),
        (13.1428, 3.482, (1.6398, 34.47)),  # 45
        (41.72296, 2.762, None),
        (-44.93701, 1.2, (1.713, 53.87)),
        (55.29041, 0.183, None),
        (30.44194, 5.164, (1.51742, 52.43)),
        (-23.21226, 13.275, None),  # 50
        (55.32273, 2.081, (1.76182, 26.52)),
        (248.35085, 0.1, None),
        (45.58601, 4.426, (1.53775, 74.7)),
        (-29.53396, 1.0, (1.90366, 31.31)),
        (-340.09512, 18.338, None),  # 55
        (INF, 1.0, (1.51633, 64.14)),
        (INF, d57, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd):
    lens = Optic("US11106022B2/example-4")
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
    # From surface 55, the last one with power, with the plates as thickness / index.
    out[f"bf_{position}"] = paraxial_focus(lens) + (
        sum(t / (glass[0] if glass else 1) for _, t, glass in table[54:-1])
    )
print(json.dumps(out))
