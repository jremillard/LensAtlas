"""US12585087B2/example-5: wide-angle lens, 8 elements, 5.95 mm, f/2.8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 7
EPD = 5.95 / 2.8
HALF_FIELD = 52.98

ROWS = [  # radius, thickness, (index, Abbe number)
    (-7.407, 0.65, (1.5439, 56)),  # 1
    (-5.451, 0.1, None),
    (-10.786, 0.6, (1.5316, 55.8)),
    (98.794, 0.33, None),
    (2.485, 0.5, (1.5316, 55.8)),  # 5
    (2.515, 0.62, None),
    (INF, 0.1, None),  # 7: stop
    (12.199, 1.29, (1.5316, 55.8)),
    (-4.975, 0.26, None),
    (-9.899, 1.05, (1.5439, 56)),  # 10
    (-5.017, 0.53, None),
    (-2.532, 0.5, (1.6707, 19.3)),
    (-4.875, 0.52, None),
    (21.739, 1.01, (1.5439, 56)),
    (-2.631, 0.18, None),  # 15
    (5.114, 1.1, (1.5439, 56)),
    (1.629, 1.01, None),
    (INF, 0.4, (1.51633, 64.1)),
    (INF, 1.2, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    1: (0.0, 8.7366e-03, -3.86975e-04, 1.04575e-05, 0.0, 0.0),
    2: (0.0, 2.31772e-02, -1.79562e-03, 6.76999e-05, 0.0, 0.0),
    3: (0.0, 3.11776e-02, -1.95264e-03, 4.93023e-05, 0.0, 0.0),
    4: (0.0, 2.14908e-02, -8.3059e-04, -7.86853e-05, 0.0, 0.0),
    5: (0.0, -4.45087e-03, 7.94719e-04, -1.36434e-03, 0.0, 0.0),
    6: (0.0, -1.28146e-03, 3.52976e-03, -1.40989e-03, 0.0, 0.0),
    8: (0.0, -1.54143e-03, -4.85062e-04, -2.88392e-04, -1.06599e-05, 0.0),
    9: (0.0, -2.69867e-02, 2.264e-03, 1.1741e-04, -1.252e-04, 0.0),
    10: (0.0, -3.4985e-02, 2.55543e-03, 0.0, 0.0, 0.0),
    11: (0.0, -2.44834e-02, -5.41931e-04, 0.0, 0.0, 0.0),
    12: (0.0, -1.40846e-02, 5.39612e-03, -1.65705e-04, 0.0, 0.0),
    13: (0.0, -2.15427e-02, 5.03438e-03, -2.49745e-04, 0.0, 0.0),
    14: (0.0, 1.07811e-02, -1.34715e-03, 1.54898e-05, 0.0, 0.0),
    15: (-5.62876, 3.33588e-02, -4.02479e-03, 1.98832e-04, -3.9212e-06, 0.0),
    16: (-2.8155, -1.21176e-02, -1.84103e-04, 9.57561e-05, -5.21006e-06, 8.6169e-08),
    17: (-4.50949, -7.94993e-03, 5.20856e-04, -2.59464e-05, 6.93402e-07, -7.59255e-09),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US12585087B2/example-5")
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
# From surface 17, the last one with power, with the plates as thickness / index.
out["bf"] = paraxial_focus(lens) + (
    sum(t / (glass[0] if glass else 1) for _, t, glass in ROWS[16:-1])
)
out["ih"] = chief_ray_height(lens)
print(json.dumps(out))
