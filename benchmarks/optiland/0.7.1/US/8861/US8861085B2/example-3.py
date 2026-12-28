"""US8861085B2/example-3: camera lens, 9 elements, 28.27 mm, f/2.86. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 11
EPD = 28.27 / 2.86
HALF_FIELD = 37.43

ROWS = [  # radius, thickness, (index, Abbe number)
    (83.802, 2.94, (1.51633, 64.1)),  # 1
    (245.595, 0.1, None),
    (42.041, 1.5, (1.6968, 55.5)),
    (20.238, 3.95, None),
    (46.879, 1.5, (1.51633, 64.1)),  # 5
    (15.577, 12.41, None),
    (28.853, 3.27, (1.804, 46.6)),
    (2185.202, 7.67, None),
    (-144.971, 2.3, (1.72916, 54.7)),
    (-30.589, 1.0, None),  # 10
    (INF, 1.6, None),  # 11: stop
    (517.258, 1.74, (1.64, 60.1)),
    (83.976, 3.13, None),
    (-15.944, 1.63, (1.76182, 26.5)),
    (168.593, 0.25, None),  # 15
    (100.956, 4.39, (1.7725, 49.6)),
    (-23.537, 0.8, None),
    (-72.175, 2.84, (1.58313, 59.4)),
    (-23.348, 37.9, None),
]

ASPHERES = {  # surface: K, A4, A6, A8
    18: (0.0, -2.48914e-05, -2.41786e-09, -2.6296e-10),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US8861085B2/example-3")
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
