"""US8400719B2/example-6: camera lens, 7 elements, 21 mm, f/1.76. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 5
EPD = 21 / 1.76
HALF_FIELD = 27.6727

ROWS = [  # radius, thickness, (index, Abbe number)
    (21.9437, 2.3791, (1.95, 45)),  # 1
    (47.7283, 0.2, None),
    (15.4191, 2.2492, (1.68893, 31.1)),
    (11.3321, 4.7357, None),
    (INF, 3.9088, None),  # 5: stop
    (-9.2215, 0.7, (1.6, 30)),
    (20.3804, 0.01, (1.56732, 42.8)),
    (20.3804, 4.4405, (1.85808, 47.3)),
    (-10.0129, 0.2, None),
    (-9.3405, 0.7, (1.62004, 36.3)),  # 10
    (-1662.6866, 0.4603, None),
    (63.7538, 3.5174, (1.95, 45)),
    (-17.4577, 16.502093, None),
]

ASPHERES = {  # surface: K, A4, A6, A8
    4: (0.0, 7.83179e-07, -4.3896e-07, 0.0),
    11: (0.0, 1.07095e-04, -6.69901e-08, -2.26973e-09),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US8400719B2/example-6")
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
