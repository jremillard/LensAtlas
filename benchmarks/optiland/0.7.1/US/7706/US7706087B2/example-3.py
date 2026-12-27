"""US7706087B2/example-3: camera lens, 8 elements, 51.6 mm, f/1.44. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 7
EPD = 51.6 / 1.44
HALF_FIELD = 23.08

ROWS = [  # radius, thickness, (index, Abbe number)
    (45.6058, 5.5, (1.772499, 49.6)),  # 1
    (296.7518, 0.1, None),
    (29.117, 5.5, (1.882997, 40.76)),
    (39.4902, 1.6, None),
    (73.068, 1.6, (1.647689, 33.79)),  # 5
    (18.4729, 9.3, None),
    (INF, 7.7, None),  # 7: stop
    (-18.3644, 1.8, (1.784696, 26.29)),
    (342.0979, 6.5, (1.804, 46.57)),
    (-30.5985, 0.2, None),  # 10
    (9394.486, 4.5, (1.834807, 42.71)),
    (-43.3481, 0.1, None),
    (-123.7741, 0.1, (1.55281, 37.63)),
    (-123.7741, 4.5, (1.772499, 49.6)),
    (-48.5167, 38.502008, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, A8
    13: (0.0, -2.7219e-06, 7.4832e-10, -2.5366e-12),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US7706087B2/example-3")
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
