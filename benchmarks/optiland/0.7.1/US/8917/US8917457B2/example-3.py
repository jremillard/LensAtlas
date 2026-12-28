"""US8917457B2/example-3: miniature camera lens, 5 elements, 4.514 mm, f/2.81. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 3  # not given in the patent
EPD = 4.514 / 2.81
HALF_FIELD = 38.845

ROWS = [  # radius, thickness, (index, Abbe number)
    (1.41, 0.456, (1.5447, 56.15)),  # 1
    (10.0, 0.055, None),
    (INF, 0.06, None),  # 3: stop
    (4.97, 0.101, (1.632, 23.41)),
    (2.1, 0.573, None),  # 5
    (-4.602, 0.679, (1.5447, 56.15)),
    (-2.249, 0.309, None),
    (-1.097, 0.558, (1.5447, 56.15)),
    (-1.012, 0.988, None),
    (-3.92, 0.151, (1.5447, 56.15)),  # 10
    (3.44, 0.925, None),
    (INF, 0.145, (1.51633, 64.14)),
    (INF, 0.1, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    1: (1.1862, -2.6373e-02, -3.7904e-02, 7.6044e-03, -3.6277e-02, 4.8617e-02, -7.4729e-02),
    2: (-50.0, 3.0971e-02, 5.9684e-04, 8.0563e-02, -9.6559e-02, 3.0944e-02, 1.0028e-01),
    4: (13.839, -2.761e-02, 6.0322e-02, -1.2309e-01, 1.0005e-01, -6.2515e-02, -7.3769e-02),
    5: (-1.2066, 4.5407e-02, 9.3364e-02, -1.8448e-02, -6.2809e-02, 1.1871e-01, -1.2456e-02),
    6: (17.748, -1.2819e-02, -3.9045e-02, 5.5413e-02, -8.3289e-03, -4.4816e-02, 4.303e-02),
    7: (0.18331, -7.1773e-03, -4.0389e-02, 1.6968e-02, 1.7457e-05, -1.6744e-02, 8.42e-03),
    8: (-0.58658, 2.4134e-02, 3.8271e-02, 7.4975e-03, -1.0439e-02, -2.1564e-03, 2.9975e-03),
    9: (-2.5007, -1.1156e-01, 6.5299e-02, -1.2934e-04, -2.6948e-03, -4.2331e-04, 1.6432e-04),
    10: (-53.031, -3.4571e-02, 2.3977e-03, 5.5234e-04, -3.8017e-05, -5.3784e-06, 4.5227e-07),
    11: (-16.695, -3.787e-02, 5.5314e-03, -1.1633e-03, 1.8755e-04, -1.8507e-05, 8.2874e-07),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US8917457B2/example-3")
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
