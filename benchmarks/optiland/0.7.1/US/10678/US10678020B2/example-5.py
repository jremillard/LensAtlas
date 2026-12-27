"""US10678020B2/example-5: miniature camera lens, 6 elements, 4.95 mm, f/2.3. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 3
EPD = 4.95 / 2.3
HALF_FIELD = 18.0

ROWS = [  # radius, thickness, (index, Abbe number)
    (1.4791, 1.0054, (1.544, 55.86)),  # 1
    (-5.2983, 0.0927, None),
    (-18.2778, 0.207, (1.661, 20.37)),  # 3: stop
    (2.9094, 0.2657, None),
    (-12.4692, 0.25, (1.661, 20.37)),  # 5
    (-14.3329, 0.7456, None),
    (-3.3439, 0.2, (1.544, 55.86)),
    (-180.0, 0.3031, None),
    (26.4563, 0.3352, (1.661, 20.37)),
    (-8.802, 0.07, None),  # 10
    (-6.4244, 0.3134, (1.535, 55.66)),
    (10.3528, 0.3, None),
    (INF, 0.21, (1.517, 64.17)),
    (INF, 0.4183, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (-1.111225, 3.28634e-02, 8.942227e-03, -1.313532e-02, 1.956592e-02, -1.903804e-02, 9.796388e-03, -2.522822e-03),
    2: (2.086958, 2.442899e-02, 7.899165e-02, -2.088425e-01, 2.667493e-01, -2.040631e-01, 8.579791e-02, -1.534673e-02),
    3: (0.0, 4.175104e-02, 1.53348e-01, -2.61536e-01, -1.506498e-01, 1.02326e+00, -1.285722e+00, 5.571249e-01),
    4: (1.7632, 9.113837e-02, 2.021856e-01, -3.241485e-01, 2.87352e-01, 3.537278e-01, -1.209249e+00, 9.229111e-01),
    5: (0.0, 7.199941e-02, 3.142971e-02, -7.123846e-03, -1.273604e-01, 7.865593e-02, 0.0, 0.0),
    6: (0.0, -3.966212e-04, 1.607501e-02, -9.007016e-02, 2.857997e-02, -1.082376e-02, 0.0, 0.0),
    7: (6.468097, -4.316073e-01, 5.04146e-01, -1.918754e-01, -1.256212e-01, -3.591276e-02, 0.0, 0.0),
    8: (98.99756, -4.466089e-01, 6.093588e-01, -8.41334e-02, -2.020811e-01, 6.612772e-02, 0.0, 0.0),
    9: (0.0, -1.352393e-01, -3.437234e-01, 7.96862e-01, -9.441483e-01, 6.207939e-01, -1.669251e-01, 0.0),
    10: (46.16474, -8.835633e-02, -2.287806e-01, 3.351658e-01, -2.250045e-01, 8.10313e-02, -8.957964e-03, 0.0),
    11: (8.042867, -3.746254e-01, 4.629353e-01, -2.540986e-01, 7.46679e-02, -9.28103e-03, 0.0, 0.0),
    12: (45.24279, -3.541534e-01, 3.915224e-01, -2.490896e-01, 7.962751e-02, -1.078389e-02, 0.0, 0.0),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US10678020B2/example-5")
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
# From surface 12, the last one with power, with the plates as thickness / index.
out["bf"] = paraxial_focus(lens) + (
    sum(t / (glass[0] if glass else 1) for _, t, glass in ROWS[11:-1])
)
out["ih"] = chief_ray_height(lens)
print(json.dumps(out))
