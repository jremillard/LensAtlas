"""US11106022B2/example-3: zoom lens, 31 elements, 20.006 to 775.222 mm, f/3.98 to 7.41. Optiland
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

POSITIONS = {  # focal length, F-number, d6, d15, d18, d57
    1: (20.006, 3.98, 3.293, 181.215, 24.104, 0.80044),
    2: (398.702, 4.06, 182.315, 3.18, 23.116, 0.797668),
    3: (775.222, 7.41, 194.575, 12.882, 1.156, 0.779567),
}


def rows(d6, d15, d18, d57):
    """Surfaces 1 to 57: radius, thickness, (index, Abbe number)."""
    return [
        (238.10302, 2.52, (1.53172, 48.84)),  # 1
        (165.6575, 13.252, (1.497, 81.61)),
        (-449.31827, 0.1, None),
        (148.96253, 11.878, (1.497, 81.61)),
        (-735.41486, 2.5, (1.83481, 42.72)),  # 5
        (332.98889, d6, None),
        (82.64288, 4.411, (1.84666, 23.78)),
        (-1280.0887, 0.1, None),
        (41.82388, 1.2, (1.84666, 23.78)),
        (33.44675, 6.303, None),  # 10
        (-113.68126, 1.2, (1.713, 53.87)),
        (120.64504, 2.903, None),
        (-76.81227, 3.098, (2.1042, 17.02)),
        (-37.01343, 1.02, (2.001, 29.13)),
        (121.23158, d15, None),  # 15
        (-57.01052, 1.01, (1.804, 46.58)),
        (47.43411, 2.1, (1.92119, 23.96)),
        (215.14459, d18, None),
        (87.37034, 5.254, (1.497, 81.61)),
        (-49.79966, 0.1, None),  # 20
        (40.80778, 6.525, (1.497, 81.61)),
        (-53.1213, 1.2, (1.72916, 54.68)),
        (-196.08794, 0.118, None),
        (43.26818, 3.22, (1.59522, 67.73)),
        (273.66697, 2.5, None),  # 25
        (INF, 2.5, None),  # 26: stop
        (-481.13817, 1.0, (1.92119, 23.96)),
        (114.83813, 1.195, None),
        (-163.27031, 1.2, (1.91082, 35.25)),
        (99.07055, 2.444, None),  # 30
        (-42.95468, 1.2, (1.91082, 35.25)),
        (97.42116, 0.1, None),
        (54.90415, 3.968, (1.51742, 52.43)),
        (-56.94655, 3.207, None),
        (209.50265, 2.898, (1.5927, 35.31)),  # 35
        (-67.23878, 0.1, None),
        (228.22078, 1.813, (1.69895, 30.13)),
        (-373.07199, 1.041, None),
        (59.45173, 2.0, (1.91082, 35.25)),
        (19.76222, 5.79, (1.62004, 36.26)),  # 40
        (-164.06062, 0.1, None),
        (35.61581, 1.463, (1.76182, 26.52)),
        (38.19232, 20.0, None),
        (-60.34129, 0.6, (1.7725, 49.6)),
        (17.93609, 2.423, (1.6398, 34.47)),  # 45
        (41.43484, 2.279, None),
        (-74.70881, 1.2, (1.713, 53.87)),
        (52.74471, 0.846, None),
        (47.78185, 3.43, (1.51742, 52.43)),
        (-31.3769, 11.57, None),  # 50
        (60.13201, 1.674, (1.76182, 26.52)),
        (124.28003, 0.749, None),
        (79.21257, 2.198, (1.53775, 74.7)),
        (-155.33659, 1.061, (1.90366, 31.31)),
        (-340.09512, 17.5, None),  # 55
        (INF, 1.0, (1.51633, 64.14)),
        (INF, d57, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd):
    lens = Optic("US11106022B2/example-3")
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
