"""US12809137B2/example-6: zoom lens, 10 elements, 11.38 to 25.03 mm, f/5.11 to 6.96. Optiland
0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 16

POSITIONS = {  # focal length, F-number, d9, d16, d18
    1: (11.38, 5.11, 21.67, 11.65, 1.29),
    2: (16.09, 5.86, 12.01, 14.69, 5.31),
    3: (25.03, 6.96, 1.9, 9.57, 15.99),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    5: (0.0, -1.5349362e-05, 2.176374e-07, -1.4083218e-10, 8.7175931e-13, 1.7117746e-14),
    6: (0.0, -7.956257e-06, 1.9020094e-07, -3.2570118e-09, 3.5023109e-11, -1.7793642e-13),
    7: (0.0, -5.1201558e-05, -3.8333535e-07, 1.5249139e-09, -1.2541753e-11, -4.2603422e-14),
    10: (0.0, 2.0693933e-05, -2.0028603e-07, 2.9531644e-08, 2.1111292e-11, 0.0),
    11: (0.0, 9.3486498e-05, 7.2501884e-07, -4.8399286e-08, 3.5882195e-09, 0.0),
    19: (0.0, 3.3136192e-05, 7.5953225e-07, -3.5954715e-08, 5.4638274e-10, -3.4392209e-12),
    20: (0.0, 1.165883e-04, 1.3146276e-07, -9.2076502e-09, 1.2984352e-10, -7.2127433e-13),
}  # fmt: skip


def rows(d9, d16, d18):
    """Surfaces 1 to 20: radius, thickness, (index, Abbe number)."""
    return [
        (30.9515, 0.9998, (1.6516, 58.54)),  # 1
        (15.0603, 4.2253, None),
        (24.0499, 0.649, (1.64, 60.08)),
        (12.1907, 0.1, (1.51876, 54.04)),
        (12.2218, 6.1419, None),  # 5
        (78.996, 1.1189, (1.54436, 56.03)),
        (16.8044, 0.748, None),
        (27.0672, 1.8998, (1.95906, 17.47)),
        (43.5278, d9, None),
        (9.6945, 2.256, (1.66121, 20.35)),  # 10
        (20.9241, 0.2602, None),
        (57.4672, 1.4169, (2.00272, 19.32)),
        (11.3095, 0.2376, None),
        (16.7101, 1.5083, (1.72916, 54.68)),
        (-24.3191, 2.3063, None),  # 15
        (INF, d16, None),  # 16: stop
        (125.5293, 3.2095, (1.43875, 94.66)),
        (-15.7059, d18, None),
        (-21.1372, 3.0, (1.54436, 56.03)),
        (-52.2299, 17.03, None),  # 20
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd):
    lens = Optic("US12809137B2/example-6")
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
    out[f"bf_{position}"] = paraxial_focus(lens)
print(json.dumps(out))
