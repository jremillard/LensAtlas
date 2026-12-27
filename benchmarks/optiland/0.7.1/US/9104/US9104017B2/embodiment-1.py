"""US9104017B2/embodiment-1: zoom lens, 25 elements, 6.8 to 139.5 mm, f/1.97 to 2.69. Optiland
0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 29

POSITIONS = {  # focal length, F-number, d16, d25, d28, d49
    1: (6.8, 1.97, 2.03, 56.69, 4.85, 8.637098),
    2: (41.21, 1.95, 42.89, 9.85, 10.81, 8.65659),
    3: (139.5, 2.69, 53.18, 9.08, 1.3, 8.638854),
}

ASPHERES = {  # surface: K, A3, A4, ... A12
    17: (-1423.17, 9.41919e-06, 3.79405e-05, -2.00743e-06, -3.60242e-09, 4.85928e-09, -2.54644e-10, -2.60328e-11, 2.12348e-12, 4.24769e-14, -4.1631e-15),
    22: (1.1598, -4.26107e-05, -1.49547e-05, -7.85671e-07, 6.2365e-08, -2.81272e-09, -1.26337e-09, 2.92291e-10, -1.91096e-12, -1.87611e-12, 7.54862e-14),
}  # fmt: skip


def rows(d16, d25, d28, d49):
    """Surfaces 1 to 49: radius, thickness, (index, Abbe number)."""
    return [
        (326.535, 3.12, (1.6968, 55.5)),  # 1
        (82.442, 19.62, None),
        (-169.843, 2.9, (1.64, 60.1)),
        (457.137, 10.36, None),
        (-1260.023, 8.66, (1.62041, 60.3)),  # 5
        (-118.623, 0.15, None),
        (542.881, 2.6, (1.89676, 23)),
        (120.218, 0.06, None),
        (119.37, 9.87, (1.497, 81.5)),
        (-458.06, 11.23, None),  # 10
        (162.023, 9.71, (1.43387, 95.1)),
        (-211.577, 0.15, None),
        (127.7, 10.54, (1.59522, 67.7)),
        (-245.288, 0.15, None),
        (51.206, 6.88, (1.59522, 67.7)),  # 15
        (82.43, d16, None),
        (223.104, 1.0, (1.883, 40.8)),
        (18.464, 6.08, None),
        (-73.56, 6.21, (1.92286, 18.9)),
        (-17.626, 0.75, (1.883, 40.8)),  # 20
        (284.333, 0.19, None),
        (27.75, 4.47, (1.56732, 42.8)),
        (-429.295, 2.31, None),
        (-25.489, 0.75, (1.883, 40.8)),
        (-144.116, d25, None),  # 25
        (-29.43, 0.75, (1.816, 46.6)),
        (61.57, 3.77, (1.8081, 22.8)),
        (-181.636, d28, None),
        (INF, 1.3, None),  # 29: stop
        (827.779, 5.35, (1.67003, 47.2)),  # 30
        (-34.493, 0.14, None),
        (60.461, 4.63, (1.51823, 58.9)),
        (-139.516, 0.2, None),
        (110.651, 6.14, (1.48749, 70.2)),
        (-34.259, 1.15, (1.883, 40.8)),  # 35
        (586.479, 35.3, None),
        (34.309, 7.35, (1.51823, 58.9)),
        (-49.152, 1.0, None),
        (-172.357, 1.0, (1.883, 40.8)),
        (26.486, 4.48, (1.48749, 70.2)),  # 40
        (152.332, 0.5, None),
        (117.611, 6.7, (1.48749, 70.2)),
        (-19.443, 1.0, (1.883, 40.8)),
        (-38.198, 1.18, None),
        (51.241, 3.38, (1.48749, 70.2)),  # 45
        (-624.228, 4.5, None),
        (INF, 33.0, (1.60859, 46.4)),
        (INF, 13.2, (1.51633, 64.2)),
        (INF, d49, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd):
    lens = Optic("US9104017B2/embodiment-1")
    lens.surfaces.add(index=0, thickness=INF)
    for i, (radius, thickness, glass) in enumerate(table, start=1):
        extra = {}
        if i in ASPHERES:
            conic, *terms = ASPHERES[i]
            extra = {
                "surface_type": "odd_asphere",
                "conic": conic,
                "coefficients": [0.0, 0.0, *terms],  # starts with r^1
            }
        lens.surfaces.add(
            index=i,
            radius=radius,
            thickness=thickness,
            material=AbbeMaterial(*glass, model="buchdahl") if glass else "air",
            is_stop=i == STOP,
            **extra,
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
    out[f"bf_{position}"] = paraxial_focus(lens)
print(json.dumps(out))
