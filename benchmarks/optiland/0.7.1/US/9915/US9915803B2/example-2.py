"""US9915803B2/example-2: camera lens, 8 elements, 1 mm, f/2.88. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 5
EPD = 1 / 2.88
HALF_FIELD = 38.87

ROWS = [  # radius, thickness, (index, Abbe number)
    (2.5432, 0.0656, (1.57957, 53.74)),  # 1
    (0.5326, 0.4071, None),
    (0.6168, 0.142, (1.7725, 49.62)),
    (1.1916, 0.1256, None),
    (INF, 0.0642, None),  # 5: stop
    (0.8504, 0.0328, (1.7552, 27.57)),
    (0.5357, 0.1398, (1.83481, 42.73)),
    (-3.2045, 0.0164, None),
    (4.7788, 0.0328, (1.69895, 30.13)),
    (1.2177, 0.1093, None),  # 10
    (-0.6377, 0.0382, (1.74077, 27.74)),
    (1.3832, 0.1011, (1.883, 40.66)),
    (-3.4888, 0.0109, None),
    (-6.4196, 0.0819, (1.7905, 45.01)),
    (-1.0007, 0.729, None),  # 15
    (INF, 0.1, (1.5168, 64.2)),
    (INF, 0.0803, None),
    (INF, 0.0382, (1.5168, 64.2)),
    (INF, 0.0382, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10
    15: (0.0, 1.2112e+00, 4.137e+00, 1.1038e+00, -1.0369e+01),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US9915803B2/example-2")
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
