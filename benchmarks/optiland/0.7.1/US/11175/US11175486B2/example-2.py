"""US11175486B2/example-2: zoom lens, 31 elements, 20.506 to 787.443 mm, f/4.12 to 7.52. Optiland
0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 22

POSITIONS = {  # focal length, F-number, d6, d14, d21
    1: (20.506, 4.12, 3.149, 193.302, 3.091),
    2: (405.615, 5.96, 133.389, 29.174, 36.98),
    3: (787.443, 7.52, 143.248, 3.451, 52.844),
}


def rows(d6, d14, d21):
    """Surfaces 1 to 57: radius, thickness, (index, Abbe number)."""
    return [
        (189.63948, 4.02, (1.54072, 47.23)),  # 1
        (109.16441, 20.0, (1.497, 81.61)),
        (-323.57508, 0.1, None),
        (125.86904, 15.98, (1.497, 81.61)),
        (-326.49142, 4.0, (1.72916, 54.68)),  # 5
        (215.5738, d6, None),
        (100.1694, 4.269, (1.90366, 31.31)),
        (-42.83623, 3.112, (1.76182, 26.52)),
        (34.29345, 4.225, None),
        (-31.73082, 1.353, (1.7725, 49.6)),  # 10
        (298.80785, 0.167, None),
        (249.3615, 4.586, (1.84666, 23.78)),
        (-27.40936, 1.01, (1.6968, 55.53)),
        (142.9054, d14, None),
        (124.51969, 2.0, (1.497, 81.61)),  # 15
        (-95.91997, 0.1, None),
        (42.70159, 3.4, (1.497, 81.61)),
        (573.69311, 2.015, None),
        (40.37521, 2.742, (1.91082, 35.25)),
        (22.11417, 4.254, (1.497, 81.61)),  # 20
        (130.44041, d21, None),
        (INF, 2.0, None),  # 22: stop
        (56.59317, 2.287, (1.84666, 23.78)),
        (-106.90562, 1.412, None),
        (-28.64033, 1.236, (1.90366, 31.31)),  # 25
        (40.75154, 1.419, None),
        (104.6591, 3.984, (1.497, 81.61)),
        (-18.44494, 2.5, None),
        (-16.33779, 1.03, (1.497, 81.61)),
        (83.64403, 1.012, None),  # 30
        (-77.97405, 3.144, (1.69895, 30.13)),
        (-17.04606, 0.1, None),
        (-10338.57625, 1.0, (1.48749, 70.24)),
        (62.3982, 0.826, None),
        (-180.74025, 1.0, (1.90366, 31.31)),  # 35
        (39.29528, 2.506, None),
        (35.1366, 1.652, (1.80518, 25.42)),
        (80.01987, 2.071, (1.72047, 34.71)),
        (-57.37712, 0.1, None),
        (27.22744, 3.684, (1.59551, 39.24)),  # 40
        (-25.61711, 0.001, None),
        (-27.8616, 1.0, (1.92286, 20.88)),
        (102.53063, 5.56, None),
        (764.66741, 1.01, (1.8045, 39.64)),
        (8.34479, 3.151, (1.80518, 25.42)),  # 45
        (19.01225, 5.75, None),
        (-75.86665, 1.0, (1.8061, 33.27)),
        (27.28969, 2.086, None),
        (33.40735, 4.379, (1.497, 81.61)),
        (-20.41437, 21.511, None),  # 50
        (19.8776, 1.974, (1.92286, 18.9)),
        (25.84424, 3.076, None),
        (-87.26561, 4.896, (1.497, 81.61)),
        (-14.15654, 1.184, (1.80518, 25.42)),
        (-21.08275, 1.624, None),  # 55
        (INF, 1.0, (1.5168, 64.2)),
        (INF, 9.908, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd):
    lens = Optic("US11175486B2/example-2")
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
