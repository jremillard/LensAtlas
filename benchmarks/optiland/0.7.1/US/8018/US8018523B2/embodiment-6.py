"""Single plastic lens for a small camera, 1.11 mm F/3.2, embodiment 6. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 1
EPD = 0.056  # no value depends on it
DISTANCE = 270.0  # of the object

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    2: (0.987438, -0.227682, 26.9446, -553.723, 5011.35, -5643.06, -260394.0, 1658030.0, -660896.0, -12588000.0),
    3: (-6326.496189, -0.991783, 42.9792, -360.441, 941.484, 5009.18, -7902.61, -197444.0, 422726.0, 1199950.0),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (INF, 0.22, None),  # 1
    (0.84805, 0.57, 1.633),
    (-3.24458, 0.299732, None),
    (INF, 0.4, 1.516),
    (INF, 0.26714, None),  # 5
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US8018523B2/embodiment-6")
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
lens = build(ROWS, distance=DISTANCE)
out["bf"] = focus(lens)
print(json.dumps(out))
