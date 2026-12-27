"""US9261684B2/example-2: zoom lens, 28 elements, 8.57 to 942.15 mm, f/1.76 to 4.97. Optiland
0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 30

POSITIONS = {  # focal length, F-number, d10, d20, d22, d29
    1: (8.57, 1.76, 1.75, 270.99, 37.8, 1.7),
    2: (20.13, 1.76, 66.14, 158.22, 72.45, 15.43),
    3: (942.15, 4.97, 202.59, 3.93, 1.46, 104.27),
}

ASPHERES = {  # surface: K, A3, A4, ... A16
    19: (-0.0374325, 4.7874714e-07, -2.1717313e-07, 7.9128387e-08, -1.1603798e-08, 1.1960309e-09, -1.1263495e-10, 9.6028727e-12, -4.4629994e-13, -3.0563472e-15, 1.163292e-15, -3.526516e-17, 3.7349174e-20, 4.6831771e-21, 1.2465624e-22),
    21: (3.4555256, -9.4296108e-07, 1.0852951e-07, -9.9003499e-09, -3.2279132e-11, 4.1682651e-11, -1.7932094e-12, 2.8696284e-15, 1.0574058e-15, -1.009593e-18, -4.3686656e-19, -6.1245204e-21, 1.3075634e-22, 6.1205335e-24, -1.0001129e-25),
    29: (-7.7189484, 6.4891351e-07, -1.0300575e-08, 8.3889243e-08, -8.9270179e-09, 5.6004986e-10, -1.8965248e-11, 2.2201939e-13, 1.370812e-15, 3.7993244e-16, -3.291962e-17, 1.127701e-18, -2.1182469e-20, 2.2216553e-22, -1.0417475e-24),
}  # fmt: skip


def rows(d10, d20, d22, d29):
    """Surfaces 1 to 55: radius, thickness, (index, Abbe number)."""
    return [
        (-2882.5532, 4.4, (1.8061, 40.92)),  # 1
        (381.1759, 1.5, None),
        (371.2247, 26.47, (1.43387, 95.2)),
        (-481.9294, 27.18, None),
        (405.0638, 18.83, (1.43387, 95.2)),  # 5
        (-1195.2648, 0.12, None),
        (252.684, 18.49, (1.43387, 95.2)),
        (1481.4139, 2.0, None),
        (191.4823, 13.6, (1.43875, 94.93)),
        (364.4369, d10, None),  # 10
        (338.5174, 3.0, (2.001, 29.13)),
        (53.6886, 9.11, None),
        (-133.6878, 2.0, (1.883, 40.76)),
        (35.4045, 7.83, (1.80809, 22.76)),
        (248.1104, 4.15, None),  # 15
        (-87.9647, 7.18, (1.80809, 22.76)),
        (-31.1691, 1.84, (1.85426, 42.57)),
        (884.3932, 0.28, None),
        (268.7159, 2.69, (1.80518, 25.42)),
        (2604.6731, d20, None),  # 20
        (2237.6953, 7.53, (1.59522, 67.74)),
        (-130.3946, d22, None),
        (127.2034, 15.56, (1.43875, 94.93)),
        (-112.6593, 3.0, (1.80518, 25.42)),
        (-385.5994, 0.1, None),  # 25
        (137.1886, 14.59, (1.43387, 95.2)),
        (-127.6513, 0.1, None),
        (568.5339, 5.27, (1.43875, 94.93)),
        (-235.2707, d29, None),
        (INF, 4.63, None),  # 30: stop
        (-63.3468, 2.0, (1.51633, 64.14)),
        (37.5379, 2.2, None),
        (50.1424, 7.81, (1.80518, 25.42)),
        (79.0003, 4.56, None),
        (97.9634, 4.62, (1.58766, 66.51)),  # 35
        (228.0141, 0.55, None),
        (243.6454, 13.73, (1.90133, 24.8)),
        (-56.0453, 0.12, None),
        (-63.3992, 4.54, (1.92694, 35.31)),
        (221.6286, 1.67, None),  # 40
        (-1894.5199, 7.63, (1.86246, 40.44)),
        (193.1185, 5.06, None),
        (137980.0407, 1.2, (1.926, 35.4)),
        (54.2093, 2.75, None),
        (63.4372, 7.2, (1.47074, 63.1)),  # 45
        (-51.7192, 3.42, None),
        (80.287, 7.69, (1.497, 81.54)),
        (-40.4076, 1.72, (1.83481, 42.73)),
        (-47.406, 0.12, None),
        (59.1704, 1.2, (1.883, 40.76)),  # 50
        (25.5406, 7.68, (1.46647, 67.59)),
        (-240.6129, 0.0, None),
        (INF, 33.0, (1.60863, 46.6)),
        (INF, 13.2, (1.51633, 64.14)),
        (INF, 18.63, None),  # 55
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd):
    lens = Optic("US9261684B2/example-2")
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
    # From surface 52, the last one with power, with the plates as thickness / index.
    out[f"bf_{position}"] = paraxial_focus(lens) + (
        sum(t / (glass[0] if glass else 1) for _, t, glass in table[51:-1])
    )
print(json.dumps(out))
