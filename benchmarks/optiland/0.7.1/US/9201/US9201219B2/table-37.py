"""US9201219B2/table-37: camera lens, 10 elements, 89.78 mm, f/2.87. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 9
EPD = 89.78 / 2.87
HALF_FIELD = 21.3

ROWS = [  # radius, thickness, (index, Abbe number)
    (801.15, 2.5, (1.66755, 41.9)),  # 1
    (43.839, 17.638, None),
    (57.889, 7.49, (1.8061, 33.3)),
    (1118.478, 3.944, None),
    (82.838, 7.64, (1.497, 81.6)),  # 5
    (-171.499, 10.144, None),
    (-197.079, 2.0, (1.56883, 56)),
    (110.909, 5.56, None),
    (INF, 7.484, None),  # 9: stop
    (-33.934, 1.4, (1.80518, 25.5)),  # 10
    (447.167, 8.5, (1.497, 81.6)),
    (-32.827, 0.25, None),
    (74.739, 5.572, (1.80101, 40.9)),
    (-133.789, 5.68, None),
    (210.515, 1.5, (1.76182, 26.6)),  # 15
    (61.029, 4.786, None),
    (210.371, 4.99, (1.80518, 25.5)),
    (-71.924, 4.434, None),
    (-59.278, 1.45, (1.56732, 42.8)),
    (235.864, 71.810484, None),  # 20
]

ASPHERES = {  # surface: K, A4
    7: (0.0, 2.067e-07),
    14: (0.0, 1.399e-06),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US9201219B2/table-37")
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
