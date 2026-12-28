"""US9459431B2/example-1: wide-angle lens, 3 elements, 1.986 mm, f/4. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
IMAGE_RADIUS = -7.4069
STOP = 4
EPD = 1.986 / 4
HALF_FIELD = 85.0

ROWS = [  # radius, thickness, (index, Abbe number)
    (4.8058, 0.8, (1.53048, 55.7)),  # 1
    (1.3, 1.0015, None),
    (2.3852, 0.8, (1.53048, 55.7)),
    (INF, 1.0918, (1.53048, 55.7)),  # 4: stop
    (-0.8636, 0.2, None),  # 5
    (-12.9751, 0.8, (1.632, 23.4)),
    (2.4223, 1.453, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    1: (-0.25796, -5.76e-03, -1.2e-03, 2.64e-04, -1.37e-05, 8.96e-08),
    2: (-0.47418, 5.0212e-02, -1.2986e-01, 6.7469e-02, -1.591e-02, 1.69e-03),
    3: (-0.24297, -1.6797e-01, 8.9188e-02, -9.329e-02, 2.945e-03, 3.24e-12),
    5: (-3.30019, -2.5941e-01, -9.566e-02, 6.61748e-01, -4.1825e-01, 1.87e-11),
    6: (-30.0, 2.4971e-02, -1.3365e-01, 1.32045e-01, -4.418e-02, 2.02e-03),
    7: (-17.605, 6.82e-04, -1.99e-02, 8.264e-03, -1.45e-03, 5.59e-05),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US9459431B2/example-1")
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
