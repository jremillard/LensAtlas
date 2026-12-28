"""US8605195B2/example-5: miniature camera lens, 4 elements, 3.294 mm, f/2.8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 3
EPD = 3.294 / 2.8
HALF_FIELD = 34.4

ROWS = [  # radius, thickness, (index, Abbe number)
    (1.378, 0.571, (1.5447, 56.2)),  # 1
    (-6.37, 0.0, None),
    (INF, 0.05, None),  # 3: stop
    (-50.422, 0.33, (1.632, 23.4)),
    (2.523, 0.445, None),  # 5
    (-2.536, 0.893, (1.5447, 56.2)),
    (-0.704, 0.126, None),
    (-2.649, 0.45, (1.5447, 56.2)),
    (1.161, 0.49, None),
    (INF, 0.145, (1.5163, 64.1)),  # 10
    (INF, 0.506504, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    1: (-0.56202, -5.2445e-03, -7.0419e-02, 1.0623e-01, -2.9497e-01, 0.0, 0.0),
    2: (7.5595, 2.774e-02, -3.5539e-02, -7.4147e-01, 9.5343e-01, 0.0, 0.0),
    4: (50.0, 1.712e-01, -6.5756e-02, -5.446e-01, 1.0906e+00, -6.3113e-01, 0.0),
    5: (4.0363, 1.6733e-01, 1.2182e-01, -4.887e-01, 1.5244e+00, -1.5559e+00, 0.0),
    6: (-0.20214, -9.533e-02, -1.332e-01, 4.4773e-01, -6.5022e-01, 5.5041e-01, 0.0),
    7: (-3.7041, -3.6731e-01, 4.2581e-01, -4.961e-01, 3.715e-01, -1.1363e-01, 0.0),
    8: (-38.577, -2.3817e-01, 1.4388e-01, -1.8988e-02, -1.8428e-02, 8.3604e-03, -1.1331e-03),
    9: (-11.076, -1.3205e-01, 7.3334e-02, -3.2747e-02, 8.7685e-03, -1.3833e-03, 9.9176e-05),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US8605195B2/example-5")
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
