"""US10976529B2/example-2: zoom lens, 24 elements, 8.09 to 186.971 mm, f/1.87 to 3. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 25

POSITIONS = {  # focal length, F-number, d12, d21, d24, d32
    1: (8.09, 1.87, 0.955, 50.959, 10.663, 35.232),
    2: (44.821, 1.87, 40.653, 2.927, 15.902, 38.326),
    3: (186.971, 3.0, 53.311, 2.223, 1.219, 41.056),
}

ASPHERES = {  # surface: K, A4, A6, ... A20
    6: (0.0, 1.0273724e-07, 2.7307824e-11, -7.3425543e-14, 1.6502042e-16, -2.2720607e-19, 1.967071e-22, -1.0191553e-25, 2.8430201e-29, -3.2498244e-33),
    13: (0.0, 4.6625688e-06, -1.4780983e-08, 2.2859284e-10, -7.0454738e-12, 1.5874656e-13, -1.9160039e-15, 1.2380204e-17, -4.0775921e-20, 5.3708373e-23),
}  # fmt: skip


def rows(d12, d21, d24, d32):
    """Surfaces 1 to 47: radius, thickness, (index, Abbe number)."""
    return [
        (-174.78583, 2.0, (1.85026, 32.35)),  # 1
        (227.30236, 2.46, None),
        (300.06787, 9.091, (1.43387, 95.18)),
        (-212.93188, 0.12, None),
        (325.50491, 8.164, (1.437, 95.1)),  # 5
        (-220.6288, 8.637, None),
        (148.8907, 8.114, (1.43387, 95.18)),
        (-476.772, 0.12, None),
        (129.70692, 9.693, (1.437, 95.1)),
        (-254.74771, 0.6, None),  # 10
        (58.34913, 4.872, (1.76385, 48.49)),
        (94.58043, d12, None),
        (76.04394, 0.9, (2.0509, 26.94)),
        (14.61771, 5.47, None),
        (-46.8489, 0.745, (1.816, 46.62)),  # 15
        (144.72094, 6.006, (1.85896, 22.73)),
        (-13.71562, 0.735, (1.95375, 32.32)),
        (290.50421, 0.343, None),
        (38.27544, 3.018, (1.78472, 25.68)),
        (-79.84569, 0.745, (1.7725, 49.6)),  # 20
        (461.6169, d21, None),
        (-28.52502, 0.745, (1.8515, 40.78)),
        (69.68872, 1.648, (1.98613, 16.48)),
        (-307.35275, d24, None),
        (INF, 1.943, None),  # 25: stop
        (-372.27272, 3.954, (1.58267, 46.42)),
        (-37.94988, 0.12, None),
        (260.63962, 3.61, (1.61293, 37)),
        (-103.98102, 0.12, None),
        (56.55036, 5.609, (1.51633, 64.14)),  # 30
        (-45.32304, 0.9, (1.95375, 32.32)),
        (-796.38315, d32, None),
        (3908.50914, 3.193, (1.6727, 32.1)),
        (-52.07417, 3.346, None),
        (45.54099, 5.762, (1.48749, 70.24)),  # 35
        (-45.55769, 0.9, (1.95375, 32.32)),
        (35.66701, 1.278, None),
        (41.29991, 7.442, (1.53775, 74.7)),
        (-26.83508, 1.136, (1.8707, 40.73)),
        (-67.53218, 1.2, None),  # 40
        (73.89348, 7.613, (1.54814, 45.78)),
        (-45.56206, 0.2, None),
        (INF, 1.0, (1.5278, 58.67)),
        (INF, 5.419, None),
        (INF, 33.0, (1.60859, 46.44)),  # 45
        (INF, 13.2, (1.51633, 64.05)),
        (INF, 5.025, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd):
    lens = Optic("US10976529B2/example-2")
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
    # From surface 42, the last one with power, with the plates as thickness / index.
    out[f"bf_{position}"] = paraxial_focus(lens) + (
        sum(t / (glass[0] if glass else 1) for _, t, glass in table[41:-1])
    )
print(json.dumps(out))
