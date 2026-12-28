"""US7755854B2/example-10: miniature camera lens, 4 elements, 3.87 mm, f/2.88. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 3.87 / 2.88
HALF_FIELD = 30.5

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, 0.05, None),  # 1: stop
    (2.844, 0.73, (1.5318, 56)),
    (-3.673, 0.21, None),
    (6.996, 0.45, (1.583, 30)),
    (1.676, 0.38, None),  # 5
    (645.499, 0.94, (1.5318, 56)),
    (-1.527, 0.68, None),
    (-53.467, 0.51, (1.5318, 56)),
    (1.654, 0.4, None),
    (INF, 0.1, (1.5163, 64.1)),  # 10
    (INF, 0.51, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    2: (-1.55924, -2.08976e-02, -6.68657e-03, -1.59126e-02, 0.0, 0.0),
    3: (-7.39959, -3.67768e-02, 2.65599e-02, -3.03052e-02, 0.0, 0.0),
    4: (17.32, -8.8625e-02, 7.14097e-02, -2.32201e-02, 0.0, 0.0),
    5: (-1.67439, -5.81163e-02, 4.31558e-02, -6.87337e-03, -1.63073e-03, 0.0),
    6: (30.0, 2.16515e-02, 3.36649e-03, 1.83147e-02, -5.45106e-03, 0.0),
    7: (-4.30385, -7.12375e-02, 4.15501e-02, -1.55104e-03, 5.50078e-03, -2.58759e-04),
    8: (30.0, -1.669e-01, 5.75819e-02, 4.08086e-04, -4.29096e-03, 7.17894e-04),
    9: (-7.43804, -9.50717e-02, 2.57742e-02, -5.09659e-03, 6.7332e-04, -5.84e-05),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US7755854B2/example-10")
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
