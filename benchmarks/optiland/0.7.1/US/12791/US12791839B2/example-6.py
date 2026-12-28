"""US12791839B2/example-6: camera lens, 5 elements, 28.07 mm, f/3.5. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 3
EPD = 28.07 / 3.5
HALF_FIELD = 37.588

ROWS = [  # radius, thickness, (index, Abbe number)
    (14.396, 0.81, (2.00069, 25.5)),  # 1
    (18.559, 2.77, None),
    (INF, 1.3, None),  # 3: stop
    (-10.693, 0.5, (1.75211, 25)),
    (29.792, 3.2, (1.816, 46.6)),  # 5
    (-13.198, 1.37, None),
    (41.129, 1.73, (2.001, 29.1)),
    (-165.45, 8.12, None),
    (-12.336, 1.7, (1.535, 55.7)),
    (-21.128, 15.0, None),  # 10
]

ASPHERES = {  # surface: K, A4, A6
    9: (0.0, 1.19175e-04, -2.16613e-07),
    10: (0.0, 1.62337e-04, -3.78328e-07),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US12791839B2/example-6")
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
