"""Near-infrared lens, 4 elements, 5.083 mm, f/2.2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 5
EPD = 0.25  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    1: (-2.4976, -0.000245659, -0.00314267, 0.000831292, 0.000452105, 2.9143e-05),
    2: (0.0, 0.00120352, 0.00194359, -9.32779e-05, 0.000349476, 0.000476111),
    3: (2.04636, 0.0169894, 0.00233948, -0.00204039, -0.00171241, 0.00109559),
    4: (0.0, 0.0173167, 0.00505259, -0.00231223, -0.000565035, 0.00417727),
    6: (23.7031, -0.0434663, -0.0231927, -0.0272808, 0.0219635, -0.0186886),
    7: (-1.10801, -0.0119873, -0.0197693, -0.00215195, -0.00361622, 0.00228346),
    8: (0.0, 0.0493839, -0.0109203, -0.00906458, 0.0032413, 0.00103739),
    9: (0.0, 0.0118861, -0.0177139, 0.00193381, 0.000124811, -2.69907e-05),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (2.53234, 0.46, 1.5267),  # 1
    (4.16824, 0.15, None),
    (2.39625, 0.68, 1.5267),
    (7.0, 0.153, None),
    (INF, 1.32, None),  # 5
    (-5.67375, 0.559, 1.6178),
    (-3.4522, 0.699, None),
    (-1.63948, 0.528, 1.5267),
    (-7.0, 0.15, None),
    (INF, 0.21, 1.5098),  # 10
    (INF, 0.49, None),  # 11
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US9904039B2/embodiment-2")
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
            material=IdealMaterial(index) if index else "air",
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
    return value(lens.paraxial.f2())


out = {}
lens = build(ROWS)
out["f"] = focal_length(lens)
print(json.dumps(out))
