"""US8400719B2/example-10: camera lens, 9 elements, 14.42 mm, f/1.76. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 5
EPD = 14.42 / 1.76
HALF_FIELD = 37.5518

ROWS = [  # radius, thickness, (index, Abbe number)
    (34.5782, 3.2887, (1.87384, 27)),  # 1
    (71.8987, 0.2, None),
    (55.9274, 1.0, (1.51788, 70.1)),
    (15.4795, 17.1461, None),
    (INF, 4.07, None),  # 5: stop
    (-8.1708, 0.7, (1.74472, 27.1)),
    (24.9435, 0.01, (1.56732, 42.8)),
    (24.9435, 3.4466, (1.883, 40.8)),
    (-13.3338, 0.2, None),
    (17.9421, 3.9772, (1.883, 40.8)),  # 10
    (-23.8031, 0.01, (1.56732, 42.8)),
    (-23.8031, 0.7, (1.6319, 34.2)),
    (15.6242, 1.4078, None),
    (23.3948, 2.6189, (1.68863, 52.9)),
    (-43.8145, 16.22604, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, A8
    15: (-1.0, 1.1057e-04, -6.27408e-08, 5.37876e-09),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US8400719B2/example-10")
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
