"""Camera lens, 13 elements, 87.8766 to 25.9505 mm, f/2.9 to 8.7. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 12
EPD = 1.0  # no value depends on it

POSITIONS = {  # object distance, d9, d11, d18, d21
    1: (INF, 1.5, 21.0666, 2.2, 12.7945),
    2: (63.418, 8.9551, 13.6116, 11.9944, 3.0),
    3: (27.465, 18.0666, 4.5, 21.106, 3.0),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    8: (0.0, -1.99576e-06, -7.78596e-10, -1.67883e-12, 5.30277e-15),
    9: (0.0, 5.38841e-06, -2.33885e-09, 2.70945e-12, 2.47653e-15),
}  # fmt: skip


def rows(d9, d11, d18, d21):
    """Surfaces 1 to 27: radius, thickness, index."""
    return [
        (98.164, 3.8639, 1.92286),  # 1
        (-784.3577, 1.0, 1.497),
        (27.5834, 17.1841, None),
        (163.4552, 6.9948, 1.497),
        (-33.5015, 0.9133, None),  # 5
        (-29.4497, 1.0, 1.84666),
        (-57.3774, 0.2, None),
        (49.1121, 9.1606, 1.59282),
        (-35.5559, d9, None),
        (-85.4429, 0.8, 1.5556),  # 10
        (36.4897, d11, None),
        (INF, 1.0, None),
        (90.9642, 0.8, 1.84666),
        (32.0307, 3.2946, None),
        (266.9782, 3.7448, 1.82748),  # 15
        (-54.3529, 0.2, None),
        (28.2447, 7.5604, 1.437),
        (-41.2961, d18, None),
        (463.2052, 2.2, 1.84666),
        (-53.034, 0.8, 1.77899),  # 20
        (22.5173, d21, None),
        (47.1906, 5.6024, 1.57279),
        (-29.6587, 2.2428, None),
        (-29.5772, 1.0, 1.56133),
        (39.5661, 34.3772, None),  # 25
        (INF, 2.5, 1.51633),
        (INF, 1.0, None),  # 27
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US12416794B2/table-3")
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
distance, *spaces = POSITIONS[1]
table = rows(*spaces)
lens = build(table)
out["f_1"] = focal_length(lens)
out["bf_1"] = focus(lens)
distance, *spaces = POSITIONS[2]
table = rows(*spaces)
lens = build(table)
out["f_2"] = focal_length(lens)
lens = build(table, distance=distance)
out["bf_2"] = focus(lens)
distance, *spaces = POSITIONS[3]
table = rows(*spaces)
lens = build(table)
out["f_3"] = focal_length(lens)
lens = build(table, distance=distance)
out["bf_3"] = focus(lens)
print(json.dumps(out))
