"""US10379325B2/example-1: camera lens, 13 elements, 24.47 mm, f/1.45. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 18
EPD = 24.47 / 1.45
HALF_FIELD = 41.48

ROWS = [  # radius, thickness, (index, Abbe number)
    (36.474, 1.9, (1.84666, 23.78)),  # 1
    (21.323, 8.38, None),
    (112.438, 2.4, (1.58313, 59.46)),
    (28.976, 13.28, None),
    (-32.245, 1.6, (1.497, 81.54)),  # 5
    (90.88, 0.43, None),
    (99.186, 7.93, (1.95375, 32.32)),
    (-39.092, 0.93, None),
    (-33.367, 1.6, (1.76182, 26.52)),
    (-106.855, 0.15, None),  # 10
    (70.236, 4.92, (1.9165, 31.6)),
    (-143.887, 7.67, None),
    (54.18, 6.43, (1.497, 81.54)),
    (-89.718, 0.15, None),
    (71.998, 6.78, (1.59522, 67.74)),  # 15
    (-42.267, 1.2, (1.66565, 35.64)),
    (34.627, 4.68, None),
    (INF, 4.73, None),  # 18: stop
    (-35.422, 6.39, (1.497, 81.54)),
    (-16.728, 1.3, (1.95375, 32.32)),  # 20
    (-58.275, 0.15, None),
    (10283.105, 7.19, (1.59522, 67.74)),
    (-26.692, 0.15, None),
    (-200.662, 6.97, (1.59522, 67.74)),
    (-28.805, 38.4, None),  # 25
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    3: (0.0, 5.26433e-05, -1.9026e-07, 5.24224e-10, -8.03466e-13, 5.94465e-16),
    4: (0.0, 5.18369e-05, -1.736e-07, 2.61614e-10, 1.88637e-13, -8.6718e-16),
    21: (0.0, 1.49805e-05, 6.9134e-09, -1.43514e-11, -2.18168e-14, 6.27236e-18),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US10379325B2/example-1")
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
