"""US8810918B2/embodiment-1: zoom lens, 18 elements, 24.7 to 73 mm, f/2.9. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 14

POSITIONS = {  # focal length, F-number, d5, d13, d24, d30
    1: (24.7, 2.9, 3.364, 19.4664, 7.2251, 42.0419),
    2: (42.5, 2.9, 19.1939, 8.281, 2.9962, 54.9368),
    3: (73, 2.9, 38.1742, 1.5, 1.2, 66.4861),
}

ASPHERES = {  # surface: conic constant, A4, A6, A8, A10
    6: (0.0, 1.45719e-05, -2.72908e-08, 1.0745e-10, -2.85587e-13),
    15: (-1.6694, -4.64766e-08, 6.37463e-09, -3.35425e-11, -4.67493e-15),
    16: (0.0, 2.04771e-06, 1.2645e-08, -7.89752e-11, 6.36275e-14),
    22: (0.0, 4.90553e-06, 1.12211e-08, -9.95818e-11, 2.1182e-13),
    29: (0.0, 5.24453e-06, -9.59672e-09, -6.16871e-11, -1.13177e-13),
    30: (0.0, 2.2571e-05, 9.35597e-09, -9.31938e-12, -1.20481e-13),
}


def rows(d5, d13, d24, d30):
    """Surfaces 1 to 30: radius, thickness, (index, Abbe number)."""
    return [
        (284.1445, 1.5, (1.84666, 23.78)),  # 1
        (91.1772, 7.5095, (1.618, 63.39)),
        (1369.2772, 0.2, None),
        (64.2551, 6.3394, (1.83481, 42.72)),
        (171.2861, d5, None),  # 5
        (438.645, 0.3, (1.5146, 49.96)),
        (120.1355, 1.0, (1.834, 37.34)),
        (18.1801, 8.4904, None),
        (-35.1683, 1.7068, (1.72916, 54.67)),
        (24.1587, 7.0, (1.90366, 31.31)),  # 10
        (-53.3407, 3.3989, None),
        (-21.5164, 0.8, (1.497, 81.61)),
        (-41.7143, d13, None),
        (INF, 1.0, None),  # 14: stop
        (36.5137, 5.675, (1.61881, 63.85)),  # 15
        (-62.6467, 0.15, None),
        (329.4506, 2.7512, (1.618, 63.39)),
        (-91.4232, 0.15, None),
        (841.9823, 4.8114, (1.497, 81.61)),
        (-33.0923, 0.8, (1.90366, 31.31)),  # 20
        (-86.5152, 2.3149, None),
        (-54.5935, 1.3, (1.83441, 37.28)),
        (38.5158, 3.0, (1.80809, 22.76)),
        (140.9661, d24, None),
        (28.319, 5.0368, (1.497, 81.61)),  # 25
        (-446.7281, 1.5, (1.90366, 31.31)),
        (61.1653, 7.3881, (1.618, 63.39)),
        (-36.7275, 0.15, None),
        (-187.7616, 1.7, (1.8061, 40.74)),
        (500, d30, None),  # 30
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd):
    lens = Optic("US8810918B2/embodiment-1")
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
    lens = build(rows(*spaces), focal / f_number)
    out[f"f_{position}"] = value(lens.paraxial.f2())
    out[f"bf_{position}"] = paraxial_focus(lens)
print(json.dumps(out))
