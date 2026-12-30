"""Folded mirror tele lens for a phone camera, 15.728 mm, f/1.92. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 3
EPD = 0.79  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    1: (0.0, -0.0017768, 0.00036557, -0.00012275, 2.6541e-05, -3.6284e-06, 3.1446e-07, -1.6195e-08, 4.4886e-10, -5.1551e-12),
    2: (0.0, -0.003694, 0.0015052, -0.00038254, 6.2797e-05, -6.4839e-06, 4.165e-07, -1.5174e-08, 2.6307e-10, -1.2449e-12),
    4: (0.0, -0.0028466, 0.0025549, -0.00070037, 0.00011943, -1.3521e-05, 1.0199e-06, -4.9337e-08, 1.3856e-09, -1.7242e-11),
    5: (0.0, -0.00039918, 0.00024547, -5.3237e-05, 6.7331e-06, -5.7194e-07, 3.2624e-08, -1.1974e-09, 2.5378e-11, -2.3548e-13),
    6: (0.0, -0.0028466, 0.0025549, -0.00070037, 0.00011943, -1.3521e-05, 1.0199e-06, -4.9337e-08, 1.3856e-09, -1.7242e-11),
    7: (0.0, -0.003694, 0.0015052, -0.00038254, 6.2797e-05, -6.4839e-06, 4.165e-07, -1.5174e-08, 2.6307e-10, -1.2449e-12),
    8: (0.0, -0.0040883, 0.00083523, -0.0022023, 0.0030374, -0.0023808, 0.0011032, -0.0003036, 4.6046e-05, -2.9773e-06),
    9: (0.0, -0.003694, 0.0015052, -0.00038254, 6.2797e-05, -6.4839e-06, 4.165e-07, -1.5174e-08, 2.6307e-10, -1.2449e-12),
    10: (0.0, 0.012449, -0.013765, 0.015168, -0.013212, 0.0077252, -0.0028756, 0.00065513, -8.3411e-05, 4.5547e-06),
    11: (0.0, 0.014513, -0.014654, 0.010589, -0.0056628, 0.002007, -0.00045233, 6.2227e-05, -4.7643e-06, 1.556e-07),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (17.03529, 1.499, 1.5831),  # 1
    (-16.34165, 0.076, None),
    (INF, 1.155, None),
    (-6.88423, 1.167, 1.5831),
    (-11.28599, -1.167, "mirror"),  # 5
    (-6.88423, -1.231, None),
    (-16.34165, -1.108, 1.5831),
    (-8.1711, 1.108, "mirror"),
    (-16.34165, 2.719, None),
    (-2.34702, 1.152, 1.6889),  # 10
    (-3.14398, 0.382, None),
    (INF, 0.21, 1.5168),
    (INF, 0.235, None),  # 13
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US11428901B2/embodiment-3")
    lens.surfaces.add(index=0, thickness=distance)
    for i, (radius, thickness, index) in enumerate(table, start=1):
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
            material="mirror" if index == "mirror" else IdealMaterial(index) if index else "air",
            is_stop=i == min(STOP, len(table)),
            **extra,
        )
    lens.surfaces.add(index=len(table) + 1)
    lens.set_aperture("EPD", EPD)
    lens.fields.set_type("angle")
    lens.fields.add(y=0)
    lens.wavelengths.add(WAVELENGTH, is_primary=True)
    return lens


def focal_length(lens):
    """1 / power, so that it does not depend on the last medium and direction."""
    y, u = lens.paraxial.marginal_ray()
    index = value(lens.surfaces.n(WAVELENGTH)[-2])
    return -value(y[1]) / (value(u[-2]) * index)


out = {}
lens = build(ROWS)
out["f"] = focal_length(lens)
out["IH"] = None  # this program cannot calculate it
print(json.dumps(out))
