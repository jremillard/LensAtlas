"""US8717686B2/example-2: camera lens, 11 elements, 31.02 mm, f/1.85. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 13
EPD = 31.02 / 1.85
HALF_FIELD = 35.53

ROWS = [  # radius, thickness, (index, Abbe number)
    (51.35, 1.5, (1.69679, 55.52)),  # 1
    (25.2423, 4.9661, None),
    (68.6565, 1.5, (1.5168, 64.11)),
    (28.1354, 0.1, (1.5205, 50.97)),
    (26.2816, 11.5436, None),  # 5
    (40.106, 3.773, (1.8348, 42.72)),
    (245.2122, 1.3, (1.51822, 58.94)),
    (55.0388, 10.2521, None),
    (35.8474, 5.4498, (1.75499, 52.31)),
    (-90.5185, 0.2911, None),  # 10
    (-1293.12, 1.3203, (1.51742, 52.31)),
    (59.5863, 2.7402, None),
    (INF, 10.97, None),  # 13: stop
    (-21.2472, 1.402, (1.78472, 25.68)),
    (62.9942, 3.171, (1.72915, 54.66)),  # 15
    (-81.0024, 2.1794, None),
    (-55.3719, 3.3993, (1.59319, 67.9)),
    (-29.4567, 0.1, None),
    (-608.4131, 5.2751, (1.804, 46.58)),
    (-29.877, 41.120063, None),  # 20
]

ASPHERES = {  # surface: K, A4, A6, A8, A10
    5: (0.0, -3.1286e-06, -6.8248e-09, 9.0137e-12, -1.546e-14),
    16: (0.0, 1.8062e-05, -5.8011e-09, 0.0, 0.0),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US8717686B2/example-2")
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
