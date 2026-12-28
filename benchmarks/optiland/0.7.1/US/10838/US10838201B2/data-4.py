"""US10838201B2/data-4: camera lens, 15 elements, 51.09 mm, f/1.24. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 11
EPD = 51.09 / 1.24
HALF_FIELD = 22.95

ROWS = [  # radius, thickness, (index, Abbe number)
    (62.022, 9.4, (1.804, 46.58)),  # 1
    (-73.65, 1.2, (1.68893, 31.07)),
    (43.632, 0.2, None),
    (36.292, 7.5, (2.001, 29.13)),
    (306.885, 0.5, None),  # 5
    (82.008, 1.2, (1.65412, 39.68)),
    (21.343, 7.45, None),
    (-226.135, 1.34, (1.66565, 35.64)),
    (34.586, 5.56, (1.95375, 32.32)),
    (200.51, 2.0, None),  # 10
    (INF, 2.0, None),  # 11: stop
    (-206.999, 9.5, (1.59522, 67.74)),
    (-20.984, 1.29, (1.738, 32.26)),
    (105.525, 0.44, None),
    (66.67, 7.29, (1.76385, 48.51)),  # 15
    (-39.441, 1.28, (1.65412, 39.68)),
    (151.359, 1.4, None),
    (229.711, 7.1, (1.883, 40.8)),
    (-47.868, 0.3, None),
    (77.851, 8.5, (1.883, 40.8)),  # 20
    (-42.153, 1.2, (1.59551, 39.24)),
    (49.261, 6.5, None),
    (-68.406, 1.2, (1.66565, 35.64)),
    (44.331, 6.8, (1.854, 40.38)),
    (-213.325, 16.85, None),  # 25
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    1: (0.0, -1.18603e-06, -3.97854e-09, 1.11659e-11, -1.80729e-14, 1.15111e-17),
    18: (0.0, -4.85779e-06, 3.34976e-08, -1.52805e-10, 4.34636e-13, -2.58798e-16),
    19: (0.0, -1.85392e-06, 1.25294e-08, -1.28774e-11, -3.75332e-14, 3.47067e-16),
    25: (0.0, 6.09163e-06, -2.63325e-08, 1.09898e-10, -2.20659e-13, 1.78857e-16),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US10838201B2/data-4")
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
