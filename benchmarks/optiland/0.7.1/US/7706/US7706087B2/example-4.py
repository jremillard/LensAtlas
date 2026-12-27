"""US7706087B2/example-4: camera lens, 8 elements, 51.6 mm, f/1.44. Optiland 0.7.1.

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
HALF_FIELD = 23.09

ROWS = [  # radius, thickness, (index, Abbe number)
    (46.0109, 5.5, (1.788001, 47.37)),  # 1
    (318.6937, 0.1, None),
    (28.5452, 5.5, (1.834807, 42.71)),
    (39.4106, 1.6, None),
    (76.5401, 1.6, (1.647689, 33.79)),  # 5
    (18.4793, 9.3, None),
    (INF, 7.7, None),  # 7: stop
    (-18.4961, 1.8, (1.805181, 25.42)),
    (31837.273, 6.5, (1.804, 46.57)),
    (-30.3764, 0.2, None),  # 10
    (5077.4803, 4.5, (1.834807, 42.71)),
    (-42.7967, 0.1, None),
    (-137.6466, 0.1, (1.55281, 37.63)),
    (-137.6466, 4.5, (1.804, 46.57)),
    (-51.5585, 38.509953, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, A8
    13: (0.0, -2.3686e-06, -1.4624e-10, -4.6597e-14),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US7706087B2/example-4")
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
