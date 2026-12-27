"""US8400719B2/example-8: camera lens, 9 elements, 16.194 mm, f/1.7. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 5
EPD = 16.194 / 1.7
HALF_FIELD = 34.3196

ROWS = [  # radius, thickness, (index, Abbe number)
    (39.6284, 3.8132, (1.89196, 36)),  # 1
    (-1570.5598, 0.2938, None),
    (-349.3441, 1.0, (1.48749, 70.4)),
    (16.7996, 12.6185, None),
    (INF, 6.1546, None),  # 5: stop
    (-8.1986, 0.7, (1.76201, 26.4)),
    (52.3484, 0.01, (1.56732, 42.8)),
    (52.3484, 3.9603, (1.883, 40.8)),
    (-12.5397, 0.2, None),
    (22.3968, 5.6346, (1.883, 40.8)),  # 10
    (-25.7974, 0.01, (1.56732, 42.8)),
    (-25.7974, 0.7, (1.65766, 32.1)),
    (23.3264, 1.7209, None),
    (32.6943, 3.1842, (1.72916, 54.7)),
    (-43.5549, 16.509828, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, A8
    14: (0.0, -2.09332e-05, -2.18855e-07, 9.61996e-10),
    15: (-1.0, 4.01307e-05, -2.61765e-07, 2.2031e-09),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US8400719B2/example-8")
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
