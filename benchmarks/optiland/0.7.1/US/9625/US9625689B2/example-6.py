"""US9625689B2/example-6: camera lens, 16 elements, 29 mm, f/1.45. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 23
EPD = 29 / 1.45
HALF_FIELD = 37.35

ROWS = [  # radius, thickness, (index, Abbe number)
    (58.989, 2.4, (1.741, 52.67)),  # 1
    (29.526, 6.92, None),
    (72.211, 2.1, (1.7725, 49.6)),
    (38.041, 0.2, (1.55389, 38.09)),
    (35.056, 12.5, None),  # 5
    (-43.678, 3.98, (1.744, 44.78)),
    (-43.282, 0.2, None),
    (91.966, 5.5, (1.74806, 50)),
    (-104.422, 3.59, None),
    (-55.0, 2.51, (1.48749, 70.4)),  # 10
    (-41.353, 1.5, (1.51742, 52.31)),
    (-63.431, 0.2, None),
    (-125.764, 1.3, (1.48749, 70.4)),
    (41.948, 0.33, None),
    (43.787, 3.35, (1.834, 37.16)),  # 15
    (93.37, 9.74, None),
    (40.425, 4.23, (1.6968, 55.52)),
    (145.955, 0.2, None),
    (38.368, 6.26, (1.6968, 55.52)),
    (-160.073, 0.2, None),  # 20
    (263.236, 1.3, (1.61266, 44.46)),
    (26.332, 5.0, None),
    (INF, 5.0, None),  # 23: stop
    (-25.587, 1.3, (1.78472, 25.68)),
    (43.936, 5.35, (1.7725, 49.6)),  # 25
    (-83.081, 2.23, None),
    (344.521, 4.42, (1.755, 52.31)),
    (-50.243, 0.2, None),
    (-102.612, 4.73, (1.7725, 49.61)),
    (-33.734, 37.31994, None),  # 30
]

ASPHERES = {  # surface: K, A4, A6, A8
    5: (-0.8446, 2.0939e-07, -8.0112e-10, -1.9789e-12),
    26: (-40.1094, 5.0595e-06, 2.8635e-08, -4.4389e-11),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US9625689B2/example-6")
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
