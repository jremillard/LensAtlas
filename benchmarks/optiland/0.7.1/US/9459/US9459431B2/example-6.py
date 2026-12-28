"""US9459431B2/example-6: wide-angle lens, 3 elements, 2.044 mm, f/4. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
IMAGE_RADIUS = -31.309
STOP = 4
EPD = 2.044 / 4
HALF_FIELD = 85.0

ROWS = [  # radius, thickness, (index, Abbe number)
    (29.809, 0.8, (1.53048, 55.7)),  # 1
    (1.971, 0.639, None),
    (4.274, 0.8, (1.632, 23.4)),
    (INF, 1.561, (1.53048, 55.7)),  # 4: stop
    (-1.013, 0.2, None),  # 5
    (2.722, 0.8, (1.632, 23.4)),
    (1.276, 1.5, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    1: (-21.881, -8.0722e-04, -9.6168e-04, 2.8488e-04, -1.7882e-05, -2.8835e-07),
    2: (-0.733, -4.2166e-04, -1.1618e-01, 9.015e-02, -2.956e-02, 3.5666e-03),
    3: (11.417, -1.8083e-01, 2.7486e-03, 6.475e-02, -1.7373e-02, -7.9106e-02),
    5: (-3.134, -3.1408e-01, 3.896e-01, -4.7998e-01, 3.8449e-01, -1.2006e-01),
    6: (-29.7866, 4.4035e-02, -1.1134e-01, 8.5438e-02, -2.9855e-02, 3.7576e-03),
    7: (-4.1415, -2.7543e-02, -3.7997e-03, 5.6178e-03, -1.6327e-03, 1.3315e-04),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US9459431B2/example-6")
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
lens.surfaces.add(index=len(ROWS) + 1, radius=IMAGE_RADIUS)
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
