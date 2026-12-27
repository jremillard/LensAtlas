"""US8379114B2/embodiment-3: zoom lens, 13 elements, 4.65 to 65.999 mm, f/3.5 to 6.13. Optiland
0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 13

POSITIONS = {  # focal length, F-number, half field, d6, d12, d13, d19, d21, d23, d25
    1: (4.65, 3.50112, 42.2347, 0.3002, 15.5839, 1.8191, 3.8107, 3.6105, 2.5047, 0.883298),
    2: (17.4, 4.80548, None, 12.8036, 5.5131, 0.3, 5.6079, 3.2039, 8.157, 0.905931),
    3: (65.9987, 6.12628, None, 23.921, 1.0, 0.3, 8.8918, 7.7778, 3.004, 0.835018),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    8: (0.0, 1.46857e-05, -1.42774e-05, 1.22101e-06, -4.56674e-08, 0.0),
    14: (0.0, -3.01432e-04, -3.70976e-05, -7.5971e-08, -6.85861e-07, 0.0),
    15: (0.0, -1.42871e-05, -7.78611e-05, -5.16677e-06, 0.0, 0.0),
    19: (0.0, 2.12628e-03, 1.85895e-04, 7.7853e-06, 5.25696e-07, 0.0),
    20: (0.0, -4.22672e-04, -1.27349e-06, 1.98123e-06, -8.48436e-08, 0.0),
    22: (0.0, -4.50474e-04, 3.922e-05, -3.01283e-06, 8.36976e-08, -1.90421e-09),
    23: (0.0, -6.25022e-04, 2.69503e-05, -1.08403e-06, -1.30107e-08, 0.0),
}  # fmt: skip


def rows(d6, d12, d13, d19, d21, d23, d25):
    """Surfaces 1 to 25: radius, thickness, (index, Abbe number)."""
    return [
        (46.2275, 0.75, (1.84666, 23.8)),  # 1
        (26.3968, 0.01, (1.56732, 42.8)),
        (26.3968, 2.7676, (1.497, 81.6)),
        (INF, 0.15, None),
        (25.5666, 2.1045, (1.72916, 54.7)),  # 5
        (96.926, d6, None),
        (80.4229, 0.3, (1.85135, 40.1)),
        (5.0694, 2.8625, None),
        (-20.5758, 0.3, (1.713, 53.9)),
        (19.7566, 0.0891, None),  # 10
        (10.5574, 1.2542, (1.94595, 18)),
        (38.9232, d12, None),
        (INF, d13, None),  # 13: stop
        (4.713, 2.6102, (1.52501, 70.3)),
        (-13.8414, 0.3, None),  # 15
        (-289.1427, 0.8717, (1.713, 53.9)),
        (-11.3879, 0.01, (1.56732, 42.8)),
        (-11.3879, 0.4, (1.684, 31.3)),
        (13.7756, d19, None),
        (-44.7241, 0.5, (1.684, 31.3)),  # 20
        (14.393, d21, None),
        (13.0871, 2.1806, (1.52501, 70.3)),
        (-22.0314, d23, None),
        (INF, 0.78, (1.5168, 64.2)),
        (INF, d25, None),  # 25
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US8379114B2/embodiment-3")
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
    lens.fields.add(y=angle)
    lens.wavelengths.add(WAVELENGTH, is_primary=True)
    return lens


def paraxial_focus(lens):
    """Distance from the last surface of the table, for light parallel to the axis."""
    y, u = lens.paraxial.marginal_ray()
    return -value(y[-2]) / value(u[-2])


def chief_ray_height(lens):
    lens.ray_tracer.set_aiming("robust")
    try:
        return abs(value(lens.trace_generic(0, 1, 0, 0, WAVELENGTH).y))
    except ValueError:  # no chief ray found
        return np.nan


out = {}
for position, (focal, f_number, angle, *spaces) in POSITIONS.items():
    table = rows(*spaces)
    lens = build(table, focal / f_number, angle or 0.0)
    out[f"f_{position}"] = value(lens.paraxial.f2())
    out[f"bf_{position}"] = paraxial_focus(lens)
    if angle:
        out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))
