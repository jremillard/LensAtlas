"""Wide projection lens for a liquid crystal television, 21.7 mm, table 2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.555  # um
STOP = 14  # not given in the patent
EPD = 1.0  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (1.91069, 9.921107e-06, -9.719141e-09, 6.886507e-12, -2.390934e-15),
    2: (0.5, 1.070129e-05, -1.190249e-08, 4.450229e-12, -2.351065e-15),
    18: (-32.4986, -1.806376e-05, -2.075073e-08, 1.004275e-10, -8.048705e-14),
    19: (1.158486, 1.009448e-05, -1.027012e-08, 5.664122e-11, -3.051688e-14),
    20: (4.133819, 3.374035e-05, -2.746039e-08, 3.157388e-12, 1.159482e-14),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (63.775, 4.55, 1.49291),  # 1
    (39.746, 10.143, None),
    (70.0, 3.0, 1.51827),
    (24.5, 5.7, None),
    (34.0, 3.0, 1.51827),  # 5
    (21.3, 13.3, None),
    (-340.06, 2.7, 1.51827),
    (480.0, 6.69, None),
    (46.195, 5.7, 1.81087),
    (-180.0, 3.4, None),  # 10
    (-79.102, 3.5, 1.83853),
    (-42.089, 8.711, None),
    (-30.0, 3.0, 1.85306),
    (31.07, 17.0, 1.6991),
    (-45.587, 2.66, None),  # 15
    (51.378, 16.0, 1.62229),
    (-87.592, 12.604, None),
    (175.0, 5.7, 1.49291),
    (-41.494, 6.9564, None),
    (-70.0, 4.6, 1.49291),  # 20
    (500.0, 0.0, 1.44671),
    (INF, 8.0, 1.44671),
    (INF, 1.6, 1.51827),
    (INF, 6.0, 1.44671),
    (INF, 4.1, 1.46579),  # 25
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6573950B1/table-2")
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
    """1 / power, so that it does not depend on the last medium and direction."""
    y, u = lens.paraxial.marginal_ray()
    index = value(lens.surfaces.n(WAVELENGTH)[-2])
    return -value(y[1]) / (value(u[-2]) * index)


out = {}
lens = build(ROWS)
out["f"] = focal_length(lens)
print(json.dumps(out))
