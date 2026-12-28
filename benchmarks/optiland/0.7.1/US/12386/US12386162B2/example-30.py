"""US12386162B2/example-30: camera lens, 11 elements, 85 mm, f/1.85. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 12
EPD = 85 / 1.85
HALF_FIELD = 14.2

ROWS = [  # radius, thickness, (index, Abbe number)
    (-74.95148, 2.5, (1.6727, 32.2)),  # 1
    (-131.91024, 0.3, None),
    (85.64889, 4.0, (1.94595, 18)),
    (120.40884, 0.3, None),
    (115.73186, 7.0, (1.59282, 68.6)),  # 5
    (-191.64403, 0.1, None),
    (48.88487, 5.0, (1.804, 46.6)),
    (63.21824, 0.2, None),
    (40.0, 10.246, (1.59282, 68.7)),
    (-287.5151, 2.5, (1.6727, 32.2)),  # 10
    (26.35774, 7.011, None),
    (INF, 20.672, None),  # 12: stop
    (-28.44113, 1.5, (1.64769, 33.7)),
    (-287.07114, 1.5, None),
    (102.0403, 5.0, (1.77377, 47.2)),  # 15
    (-53.66013, 1.5, None),
    (-88.84311, 4.5, (1.497, 81.6)),
    (-33.17367, 15.892, None),
    (-397.22387, 4.0, (1.94595, 18)),
    (-86.37143, 4.578, None),  # 20
    (-52.43868, 2.0, (1.64769, 33.7)),
    (143.09995, 11.943, None),
    (INF, 2.0, (1.5168, 64.1)),
    (INF, 1.0, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10
    16: (0.0, 4.49957e-06, 4.10925e-09, -1.26128e-11, 2.42467e-14),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US12386162B2/example-30")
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
# From surface 22, the last one with power.
out["bf"] = paraxial_focus(lens) + sum(thickness for _, thickness, _ in ROWS[21:-1])
out["ih"] = chief_ray_height(lens)
print(json.dumps(out))
