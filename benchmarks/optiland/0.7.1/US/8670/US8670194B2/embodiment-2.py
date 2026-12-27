"""US8670194B2/embodiment-2: camera lens, 6 elements, 14.5 mm, f/2.58. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 5
EPD = 14.5 / 2.58
HALF_FIELD = 37.2105

ROWS = [  # radius, thickness, (index, Abbe number)
    (51.9571, 0.5, (1.48749, 70.4)),  # 1
    (9.1546, 3.3106, None),
    (15.4098, 2.6208, (1.80825, 40.9)),
    (68.2699, 3.981, None),
    (INF, 3.5632, None),  # 5: stop
    (INF, 1.5746, None),
    (-6.1257, 0.5, (1.75211, 25)),
    (229.167, 2.7588, (1.883, 40.8)),
    (-10.1817, 0.2, None),
    (32.733, 4.2114, (1.66547, 55.2)),  # 10
    (-11.6377, 2.4263, None),
    (-286.4565, 0.9, (1.684, 31.3)),
    (53.169, 15.152092, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    3: (0.0, 1.99e-05, 4.7e-06, -1.98e-07, 3.95e-09, -3.4e-11, 0.0),
    4: (0.0, -4.01e-05, 1.06e-05, -8.67e-07, 3.37e-08, -6.64e-10, 5.11e-12),
    10: (0.0, -2.71e-05, 9.65e-07, -2.36e-08, 1.99e-10, 0.0, 0.0),
    11: (0.0, 1.72e-04, -7.87e-07, 3.15e-08, -5.6e-10, 4.2e-12, 0.0),
    12: (0.0, 3.96e-05, -1.24e-06, 1.41e-08, -8.76e-11, 2.33e-13, 0.0),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US8670194B2/embodiment-2")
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
