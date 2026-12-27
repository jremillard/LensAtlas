"""US9195031B2/example-3: miniature camera lens, 5 elements, 3.8 mm, f/2.25. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 3.8 / 2.25
HALF_FIELD = 37.3

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.235, None),  # 1: stop
    (1.415, 0.651, (1.544, 55.57)),
    (-17.597, 0.039, None),
    (-77.642, 0.2, (1.635, 23.97)),
    (2.684, 0.477, None),  # 5
    (45.56, 0.229, (1.635, 23.97)),
    (17.406, 0.306, None),
    (-2.707, 0.667, (1.544, 55.57)),
    (-0.856, 0.336, None),
    (-6.585, 0.26, (1.535, 56.16)),  # 10
    (1.26, 0.26, None),
    (INF, 0.21, (1.517, 64.2)),
    (INF, 0.813, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    2: (-5.692, 2.441e-01, -1.796e-01, 1.266e-01, -2.4e-03, -6.365e-02, -1.738e-02),
    3: (0.0, 2.794e-02, 1.067e-02, -2.808e-01, 3.587e-01, -3.105e-01, 1.012e-01),
    4: (0.0, 4.981e-02, -1.114e-02, 1.041e-01, -6.256e-01, 8.081e-01, -3.081e-01),
    5: (5.541, 1.632e-03, 8.473e-02, -4.056e-03, -2.373e-01, 3.053e-01, -3.097e-02),
    6: (0.0, -2.213e-01, -1.538e-01, 2.846e-01, -1.661e-01, 1.128e-02, 0.0),
    7: (-33.89, -1.947e-01, -7.219e-02, 1.175e-01, -3.009e-02, 1.255e-02, 0.0),
    8: (1.749, -4.057e-02, 8.072e-02, -1.592e-01, 1.98e-01, -9.759e-02, 1.639e-02),
    9: (-3.338, -1.444e-01, 1.395e-01, -8.415e-02, 4.177e-02, -1.02e-02, 5.131e-04),
    10: (0.0, -3.639e-03, -2.071e-02, 8.567e-03, -6.468e-04, -1.254e-04, 1.597e-05),
    11: (-9.975, -6.512e-02, 1.644e-02, -4.967e-03, 1.003e-03, -1.212e-04, 6.876e-06),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US9195031B2/example-3")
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
# From surface 11, the last one with power, with the plates as thickness / index.
out["bf"] = paraxial_focus(lens) + (
    sum(t / (glass[0] if glass else 1) for _, t, glass in ROWS[10:-1])
)
out["ih"] = chief_ray_height(lens)
print(json.dumps(out))
