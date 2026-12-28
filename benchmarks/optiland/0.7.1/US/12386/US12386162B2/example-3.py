"""US12386162B2/example-3: camera lens, 14 elements, 51.6 mm, f/1.86. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 13
EPD = 51.6 / 1.86
HALF_FIELD = 23.0

ROWS = [  # radius, thickness, (index, Abbe number)
    (-43.62202, 1.8, (1.95375, 32.3)),  # 1
    (62.41759, 5.0, (1.84666, 23.8)),
    (-281.93425, 0.654, None),
    (-167.37782, 5.5, (1.59319, 67.9)),
    (-40.10469, 0.476, None),  # 5
    (INF, 0.0, None),
    (39.95627, 0.1, (1.56093, 36.6)),
    (41.35117, 6.0, (1.83481, 42.7)),
    (-308.32218, 0.2, None),
    (32.49687, 8.5, (1.49782, 82.6)),  # 10
    (-50.34522, 1.5, (1.58144, 41)),
    (20.84633, 5.4, None),
    (INF, 11.043, None),  # 13: stop
    (INF, 3.1, None),
    (-19.87542, 1.1, (1.6727, 32.2)),  # 15
    (-102.49215, 0.2, None),
    (349.06334, 4.8, (1.755, 52.3)),
    (-33.68733, 0.1, (1.56093, 36.6)),
    (-30.204, 1.7, None),
    (-294.17915, 6.9, (1.49782, 82.6)),  # 20
    (-26.73936, 3.0, None),
    (-208.87897, 3.5, (2.00069, 25.5)),
    (-59.64897, 4.172, None),
    (-45.02223, 2.0, (1.62004, 36.4)),
    (-133.33333, 2.419, None),  # 25
    (-45.0, 2.0, (1.62004, 36.4)),
    (224.57692, 11.236, None),
    (INF, 1.6, (1.5168, 64.1)),
    (INF, 1.0, None),
]

ASPHERES = {  # surface: K, A4, A6
    7: (0.0, -1.1714e-06, 4.04242e-10),
    19: (0.0, 1.13379e-05, 1.62636e-08),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US12386162B2/example-3")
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
# From surface 27, the last one with power.
out["bf"] = paraxial_focus(lens) + sum(thickness for _, thickness, _ in ROWS[26:-1])
out["ih"] = chief_ray_height(lens)
print(json.dumps(out))
