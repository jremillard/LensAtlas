"""US7136231B2/example-1: zoom lens, 17 elements, 31.169 to 299.993 mm, f/3.6 to 6.6. Optiland
0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 15

POSITIONS = {  # focal length, F-number, d5, d14, d25, d30
    1: (31.169, 3.6, 1.692, 27.147, 4.956, 46.218471),
    2: (112.18, 5.6, 38.508, 12.174, 0.91, 82.188578),
    3: (299.993, 6.6, 62.092, 1.502, 0.033, 100.100133),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    6: (63.5192, 7.6611e-07, 1.7093e-09, -2.1081e-11, 1.0148e-13),
    21: (-2.0025, -5.4592e-07, -3.975e-09, 2.0368e-11, 1.8147e-13),
    26: (-20.8163, 1.9335e-07, -2.0631e-08, 1.4059e-10, 0.0),
    27: (-0.6171, 6.9273e-06, -1.0557e-08, 1.5108e-10, -3.988e-13),
}  # fmt: skip


def rows(d5, d14, d25, d30):
    """Surfaces 1 to 30: radius, thickness, (index, Abbe number)."""
    return [
        (128.0762, 2.0, (1.79504, 28.56)),  # 1
        (74.711, 8.0, (1.49782, 82.52)),
        (-301.449, 0.1, None),
        (62.5606, 5.2, (1.49782, 82.52)),
        (174.0263, d5, None),  # 5
        (133.1122, 0.2, (1.55389, 38.09)),
        (110.0, 1.0, (1.7725, 49.61)),
        (18.5937, 4.8, None),
        (-68.9214, 1.0, (1.83481, 42.72)),
        (80.9399, 0.1, None),  # 10
        (31.2602, 4.2, (1.80809, 22.76)),
        (-61.8236, 1.2, None),
        (-26.3434, 1.0, (1.7725, 49.61)),
        (302.0857, d14, None),
        (INF, 0.5, None),  # 15: stop
        (32.0, 3.5, (1.72916, 54.66)),
        (-631.6375, 0.1, None),
        (21.1207, 4.0, (1.49782, 82.52)),
        (248.3602, 1.0, (1.834, 37.17)),
        (28.9425, 3.0, None),  # 20
        (49.5392, 3.0, (1.74442, 49.52)),
        (-39.8231, 1.0, (1.84666, 23.78)),
        (-121.9266, 3.0, None),
        (-26.5552, 1.0, (1.83481, 42.72)),
        (-220.0557, d25, None),  # 25
        (53.1534, 4.0, (1.6779, 55.34)),
        (-20.406, 0.1, None),
        (-117.6204, 4.0, (1.64769, 33.8)),
        (-14.2583, 1.0, (1.83481, 42.72)),
        (71.3854, d30, None),  # 30
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd):
    lens = Optic("US7136231B2/example-1")
    lens.surfaces.add(index=0, thickness=INF)
    for i, (radius, thickness, glass) in enumerate(table, start=1):
        extra = {}
        if i in ASPHERES:
            conic, *terms = ASPHERES[i]
            extra = {
                "surface_type": "even_asphere",
                "conic": conic,
                "coefficients": [0.0, *terms],  # starts with r^2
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
