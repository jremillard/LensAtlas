"""US9110231B2/embodiment-5: camera lens, 12 elements, 1 mm, f/1.25. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 9
EPD = 1 / 1.25
HALF_FIELD = 43.6641

ROWS = [  # radius, thickness, (index, Abbe number)
    (3.4734, 0.0859, (1.62041, 60.3)),  # 1
    (0.9395, 1.0475, None),
    (-1.238, 0.0687, (1.84666, 23.8)),
    (9.6955, 0.3983, (1.95375, 32.3)),
    (-1.585, 0.0043, None),  # 5
    (1.3418, 0.556, (1.816, 46.7)),
    (-1.9723, 0.0515, (1.72825, 28.3)),
    (47.1433, 0.0703, None),
    (INF, 0.1718, None),  # 9: stop
    (-2.6529, 0.0515, (1.64769, 33.8)),  # 10
    (1.3961, 0.1652, (2.001, 29.1)),
    (9.8345, 0.0749, None),
    (2.0988, 0.0881, (1.8042, 46.5)),
    (6.106, 0.2704, None),
    (-2.9141, 0.0387, (1.82115, 24.1)),  # 15
    (4.8875, 0.0974, None),
    (4.7545, 0.339, (1.7433, 49.2)),
    (-0.8785, 0.0429, None),
    (-1.3546, 0.2562, (1.48749, 70.4)),
    (-0.7409, 0.0515, (1.82115, 24.1)),  # 20
    (-3.0461, 0.451486, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    15: (0.0, -6.39656e-01, 7.24302e-01, -1.17882e+01, 5.08219e+01, -9.65294e+01),
    21: (0.0, -9.70337e-03, -3.89218e-01, 1.16112e+00, -1.65673e+00, 1.04114e+00),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US9110231B2/embodiment-5")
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
