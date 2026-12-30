"""Wide-angle lens, 5 elements, 0.94 mm, f/2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 7
EPD = 0.047  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    3: (0.0, 0.156494, -0.1148954, 0.0349747, -0.005667772, 0.0004824406, -1.698716e-05),
    4: (-0.08459917, 0.3424019, -0.1653788, -0.008983209, 0.01413531, -0.001918759, 0.0),
    5: (0.0, 0.1402155, -0.09368663, 0.1125311, -0.07114236, 0.01925347, -0.001834013),
    6: (0.0, 0.05683552, 0.02922295, -0.02340495, 0.01540024, 0.0, 0.0),
    10: (53.2, -0.08278411, -0.07165862, 0.03903469, -0.03898372, 0.0, 0.0),
    11: (0.0, -0.03558933, -0.04555847, 0.01729529, -0.004937456, 0.0007998377, 0.0),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (11.0986, 1.0, 1.744),  # 1
    (2.9092, 2.7939, None),
    (28.0, 0.53, 1.535),
    (1.8, 0.589, None),
    (7.7274, 2.0078, 1.661),  # 5
    (INF, 1.0568, None),
    (INF, 0.2599, None),
    (2.1954, 1.897, 1.55),
    (-1.7899, 0.05, None),
    (13.9835, 0.5955, 1.661),  # 10
    (8.4965, 0.3303, None),
    (INF, 0.61, 1.517),
    (INF, 1.2509, None),  # 13
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US10656378B2/example-5")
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


def focus(lens):
    """Paraxial, from the last row of the table."""
    y, u = lens.paraxial.marginal_ray()
    return -value(y[-2]) / value(u[-2])


out = {}
lens = build(ROWS)
out["f"] = focal_length(lens)
out["bf"] = focus(lens)
print(json.dumps(out))
