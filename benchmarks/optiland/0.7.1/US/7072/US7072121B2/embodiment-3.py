"""Zoom lens, 3 elements, 1.81 to 4.46 mm, f/2.84 to 4.3. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 3
EPD = 0.09  # no value depends on it

POSITIONS = {  # d2, d4, d6, d10
    1: (4.331, 0.6, 0.356, 0.866383),
    2: (3.043, 0.623, 0.857, 0.866383),
    3: (1.402, 0.836, 1.663, 0.866383),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (0.0, -0.00294614, 0.0017993, -0.000251304, 7.35198e-05),
    2: (0.0, -0.0203793, 0.00640211, -0.0133303, 0.00149379),
    3: (-0.336534, -0.00443602, -0.0314828, 0.00400059, -0.0596606),
    4: (-3.4072, 0.00260252, -0.0233845, -0.0437045, -0.0103127),
    5: (0.0, 0.131225, -0.0900002, 0.00197618, 0.154858),
    6: (0.0, 0.207066, 0.0384006, -0.00232683, 0.226322),
}  # fmt: skip


def rows(d2, d4, d6, d10):
    """Surfaces 1 to 10: radius, thickness, index."""
    return [
        (9.084, 0.45, 1.5247),  # 1
        (1.38, d2, None),
        (1.487, 0.98, 1.5247),
        (-2.007, d4, None),
        (-1.982, 0.4, 1.607),  # 5
        (12.175, d6, None),
        (INF, 0.55, 1.517),
        (INF, 0.4, None),
        (INF, 0.4, 1.517),
        (INF, d10, None),  # 10
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7072121B2/embodiment-3")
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
table = rows(*POSITIONS[1])
lens = build(table)
out["f_1"] = focal_length(lens)
out["bf_1"] = focus(lens)
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
out["bf_2"] = focus(lens)
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
out["bf_3"] = focus(lens)
print(json.dumps(out))
