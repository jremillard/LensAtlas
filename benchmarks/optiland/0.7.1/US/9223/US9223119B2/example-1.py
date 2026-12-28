"""US9223119B2/example-1: camera lens, 13 elements, 18.5 mm, f/3.35. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 15
EPD = 18.5 / 3.35
HALF_FIELD = 36.44

ROWS = [  # radius, thickness, (index, Abbe number)
    (40.021, 1.6, (1.90366, 31.3)),  # 1
    (16.547, 0.05, (1.58306, 30.2)),
    (15.35, 8.75, None),
    (-767.469, 1.2, (1.60311, 60.6)),
    (39.369, 0.5, None),  # 5
    (26.962, 4.5, (1.84666, 23.9)),
    (92.015, 35.92, None),
    (15.398, 1.5, (1.48749, 70.2)),
    (25.036, 3.5, None),
    (30.259, 2.5, (1.58313, 59.4)),  # 10
    (-384.617, 1.0, None),
    (936.559, 1.0, (1.8061, 33.3)),
    (13.831, 4.5, (1.6898, 62.7)),
    (-18.019, 0.5, None),
    (INF, 2.6, None),  # 15: stop
    (47.057, 2.5, (1.84666, 23.9)),
    (-20.785, 1.0, (1.86482, 45.2)),
    (12.673, 2.09, None),
    (82.421, 1.5, (1.52996, 55.8)),
    (132.64, 0.5, None),  # 20
    (-59.172, 1.0, (1.69198, 28.2)),
    (14.508, 3.5, (1.80052, 49.3)),
    (-71.243, 0.0, None),
    (INF, 20.56, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    3: (-0.331777, 2.01452e-06, 6.77677e-10, 2.59096e-11, -2.5375e-13, 0.0),
    10: (4.83732, -1.27633e-04, -3.56885e-07, -2.74186e-08, -3.35246e-11, 3.75036e-12),
    11: (-3278.06, -1.04354e-05, -3.24425e-08, -3.55228e-08, 2.46465e-10, 1.36015e-12),
    20: (-689.688, 5.60844e-06, -4.92965e-07, -4.03877e-09, 1.14547e-10, 0.0),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US9223119B2/example-1")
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
