"""US12791842B2/example-4: camera lens, 9 elements, 28.802 mm, f/2.86. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 6
EPD = 28.802 / 2.86
HALF_FIELD = 37.036

ROWS = [  # radius, thickness, (index, Abbe number)
    (-33.60557, 0.9, (1.5927, 35.27)),  # 1
    (24.37821, 0.3, None),
    (21.3664, 2.4, (1.8485, 43.79)),
    (-64.21743, 0.1, (1.56093, 36.64)),
    (-64.21743, 1.0, None),  # 5
    (INF, 4.1, None),  # 6: stop
    (48.57194, 2.7, (2.001, 29.12)),
    (-16.54854, 0.7, (1.71736, 29.57)),
    (50.38696, 3.8, None),
    (-11.12244, 1.0, (1.80809, 22.74)),  # 10
    (-43.70934, 0.2, None),
    (-628.97652, 7.0, (1.75501, 51.15)),
    (-16.5602, 4.3, None),
    (326.4043, 3.9, (1.76802, 49.23)),
    (-38.59856, 4.4, None),  # 15
    (-23.79495, 1.0, (1.58144, 40.98)),
    (-129.23419, 9.782, None),
    (INF, 1.6, (1.5168, 63.88)),
    (INF, 0.859805, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10
    5: (4.6512, 1.32957e-05, 3.7189e-08, 0.0, 0.0),
    13: (-0.5677, -1.05001e-05, -8.81582e-08, 4.96402e-10, -7.84585e-13),
    15: (0.0, 1.632e-05, 5.26856e-08, -1.38087e-10, 2.83555e-13),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US12791842B2/example-4")
lens.surfaces.add(index=0, thickness=INF)
for i, (radius, thickness, glass) in enumerate(ROWS, start=1):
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
lens.surfaces.add(index=len(ROWS) + 1)
lens.set_aperture("EPD", EPD)
lens.fields.set_type("angle")
lens.fields.add(y=0)
lens.fields.add(y=HALF_FIELD)
lens.wavelengths.add(WAVELENGTH, is_primary=True)
lens.ray_tracer.set_aiming("robust")


def paraxial_focus(lens):
    """Distance from the last surface of the table, for light parallel to the axis."""
    y, u = lens.paraxial.marginal_ray()
    return -value(y[-2]) / value(u[-2])


def chief_ray_height(lens):
    try:
        return abs(value(lens.trace_generic(0, 1, 0, 0, WAVELENGTH).y))
    except ValueError:  # no chief ray found
        return np.nan


out = {"f": value(lens.paraxial.f2())}
out["bf"] = paraxial_focus(lens)
out["ih"] = chief_ray_height(lens)
print(json.dumps(out))
