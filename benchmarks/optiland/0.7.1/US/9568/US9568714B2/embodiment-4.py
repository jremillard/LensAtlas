"""Small wide-angle projection lens f/2.8, embodiment 4. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 5
EPD = 0.062  # no value depends on it
DISTANCE = 467.0  # of the object

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16
    1: (-7.9657, 0.10906, -0.038592, 0.0077024, 4.1868e-05, -0.00046155, 0.00011588, -1.0222e-05),
    2: (-197.4554, 0.30748, -0.21935, 0.2651, -0.1616, -0.0033563, 0.048965, -0.0149),
    6: (-113.1454, 0.0014424, 0.0026764, -0.0043362, 0.00045128, -0.0019827, 0.0011772, 0.00030526),
    7: (-2.2567, -0.0070733, -0.00094089, 0.002484, -0.0013392, 0.0011284, -0.00077586, 0.00017837),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (-1.1657, 0.4679, 1.5351),  # 1
    (-4.2718, 0.6078, None),
    (INF, 2.567, 1.5168),
    (INF, 0.2031, None),
    (INF, 1.32, None),  # 5
    (7.211, 1.6244, 1.5351),
    (-2.4405, 0.05, None),
    (-64.3842, 0.9, 1.6385),
    (-3.4327, 2.9022, None),  # 9
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US9568714B2/embodiment-4")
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
out["image"] = focus(lens)
print(json.dumps(out))
