"""US8917457B2/example-6: miniature camera lens, 6 elements, 4.677 mm, f/2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 5  # not given in the patent
EPD = 4.677 / 2
HALF_FIELD = 37.583

ROWS = [  # radius, thickness, (index, Abbe number)
    (5.612, 0.303, (1.5447, 56.15)),  # 1
    (-8.227, 0.223, None),
    (4.988, 0.406, (1.5447, 56.15)),
    (-73.606, 0.035, None),
    (INF, 0.02, None),  # 5: stop
    (2.105, 0.14, (1.632, 23.41)),
    (1.333, 0.952, None),
    (60.032, 0.26, (1.5447, 56.15)),
    (-15.762, 0.231, None),
    (-6.416, 1.095, (1.5447, 56.15)),  # 10
    (-1.723, 1.079, None),
    (-1.639, 0.1, (1.5447, 56.15)),
    (116.008, 0.751, None),
    (INF, 0.3, (1.51633, 64.14)),
    (INF, 0.104, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (-20.204, -3.4955e-02, 5.2263e-03, 3.0448e-03, -3.3055e-05, 3.214e-05, -1.5426e-05, 0.0),
    2: (7.6847, 5.0785e-03, 3.9891e-03, -1.0573e-03, 1.2837e-03, 2.1157e-04, -9.3954e-05, 0.0),
    3: (13.756, 9.3328e-02, -2.9089e-02, 1.5944e-03, 7.7804e-03, -6.8442e-03, 2.5451e-03, 0.0),
    4: (-21.318, 6.5374e-02, -6.1064e-02, 7.2735e-03, 3.4357e-02, -2.5005e-02, 6.2994e-03, 0.0),
    6: (-17.394, -7.8919e-02, 6.692e-02, -5.4565e-02, 4.3076e-02, -1.088e-02, -3.1093e-03, 0.0),
    7: (-7.0055, -1.7975e-02, 5.5494e-02, -1.9592e-02, -1.1186e-03, 2.3168e-02, -1.8732e-02, 4.7701e-03),
    8: (-8202000000000000.0, -1.02e-01, 2.4898e-02, -4.0603e-02, -2.8391e-03, 6.1862e-03, 8.1062e-04, 0.0),
    9: (30.0, -1.1381e-01, 6.5209e-02, -4.2908e-02, 5.6053e-04, 8.2644e-03, -1.7757e-03, 0.0),
    10: (4.256, -5.4578e-02, 4.1312e-02, -4.2704e-03, -2.6592e-03, 8.8542e-04, -8.4898e-05, 0.0),
    11: (-2.9915, -5.5756e-02, 1.4431e-02, -3.4527e-03, 8.5973e-04, 2.3008e-05, -2.2992e-05, 0.0),
    12: (-2.5186, -2.823e-02, 2.5011e-03, 7.2549e-04, -2.6539e-04, 2.9068e-05, -4.7175e-07, 0.0),
    13: (625.55, -1.8424e-02, 7.5664e-04, 5.1508e-05, -1.3058e-05, -1.3096e-06, 2.3072e-07, 0.0),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US8917457B2/example-6")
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
# From surface 13, the last one with power, with the plates as thickness / index.
out["bf"] = paraxial_focus(lens) + (
    sum(t / (glass[0] if glass else 1) for _, t, glass in ROWS[12:-1])
)
out["ih"] = chief_ray_height(lens)
print(json.dumps(out))
