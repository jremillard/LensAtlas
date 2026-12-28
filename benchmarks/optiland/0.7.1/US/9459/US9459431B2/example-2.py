"""US9459431B2/example-2: wide-angle lens, 3 elements, 2.086 mm, f/4. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
IMAGE_RADIUS = -8.3306
STOP = 4
EPD = 2.086 / 4
HALF_FIELD = 85.0

ROWS = [  # radius, thickness, (index, Abbe number)
    (6.1841, 0.8, (1.53048, 55.7)),  # 1
    (1.3, 0.8543, None),
    (3.1221, 0.8, (1.53048, 55.7)),
    (INF, 1.894, (1.53048, 55.7)),  # 4: stop
    (-0.3577, 0.2, None),  # 5
    (-0.4501, 0.8, (1.632, 23.4)),
    (5.4937, 1.5, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    1: (-2.37474, -5.77e-03, -1.23e-03, 3.01e-04, -1.23e-05, -2.12e-07),
    2: (-0.64061, -7.287e-02, -5.18e-02, 4.3297e-02, -8.81e-03, 7.86e-04),
    3: (4.235883, -1.1207e-01, 5.5411e-02, 2.4393e-02, -3.602e-02, -2.99e-02),
    5: (-3.07936, -2.4704e-01, -5.95e-03, 3.50232e-01, -3.1983e-01, 9.05e-02),
    6: (-10.1558, 2.08573e-01, -2.1939e-01, 1.25986e-01, -3.776e-02, 4.38e-03),
    7: (2.661032, 2.7001e-02, -2.896e-02, 9.531e-03, -1.55e-03, 8.07e-05),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US9459431B2/example-2")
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
