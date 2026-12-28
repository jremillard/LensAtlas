"""US9417436B2/example-3: camera lens, 14 elements, 35.22 mm, f/1.45. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 19
EPD = 35.22 / 1.45
HALF_FIELD = 31.56

ROWS = [  # radius, thickness, (index, Abbe number)
    (58.151, 3.67, (1.58313, 59.4)),  # 1
    (26.609, 11.23, None),
    (INF, 1.93, (1.48749, 70.2)),
    (47.766, 4.41, None),
    (426.728, 3.71, (1.91082, 35.3)),  # 5
    (-139.476, 5.84, None),
    (-39.277, 1.84, (1.59551, 39.2)),
    (305.406, 2.09, None),
    (84.082, 7.09, (1.883, 40.8)),
    (-80.281, 0.2, None),  # 10
    (620.405, 7.2, (1.497, 81.5)),
    (-40.008, 1.2, (1.7552, 27.5)),
    (-66.912, 7.63, None),
    (44.776, 5.91, (1.91082, 35.3)),
    (-1578.636, 0.97, None),  # 15
    (183.879, 5.12, (1.497, 81.5)),
    (-53.836, 1.56, (1.65412, 39.7)),
    (29.931, 5.99, None),
    (INF, 6.96, None),  # 19: stop
    (-22.265, 1.86, (1.7552, 27.5)),  # 20
    (-2294.463, 3.56, (1.59522, 67.7)),
    (-63.002, 0.23, None),
    (89.422, 7.14, (1.59522, 67.7)),
    (-34.732, 0.3, None),
    (-141.12, 4.33, (1.854, 40.4)),  # 25
    (-44.005, 39.019573, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    2: (0.0, -6.70614e-07, -3.58847e-09, 6.59574e-12, -1.46451e-14, 8.71825e-18),
    25: (0.0, -6.60341e-06, -7.419e-10, -4.55318e-12, 2.18534e-15, -1.01563e-18),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US9417436B2/example-3")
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
