"""US12754396B2/example-3: wide-angle lens, 16 elements, 24.257 mm, f/2.55. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 17
EPD = 24.257 / 2.55
HALF_FIELD = 49.451

ROWS = [  # radius, thickness, (index, Abbe number)
    (37.3629, 1.5, (1.8042, 46.5)),  # 1
    (17.7043, 2.8813, None),
    (24.381, 1.5, (1.55332, 71.7)),
    (16.934, 12.3584, None),
    (-65.6294, 3.0, (1.437, 95.1)),  # 5
    (30.836, 0.01, (1.56732, 42.8)),
    (30.836, 10.0, (1.85883, 30)),
    (-406.3603, 1.9303, None),
    (-32.6178, 3.0, (1.92119, 24)),
    (305.9965, 0.3113, None),  # 10
    (37.3649, 6.4307, (1.80998, 40.9)),
    (-57.5749, 2.7501, None),
    (50.3717, 1.2, (1.73037, 32.2)),
    (19.9152, 0.01, (1.56732, 42.8)),
    (19.9152, 7.2716, (1.55032, 75.5)),  # 15
    (-24.8424, 0.3, None),
    (INF, 2.3987, None),  # 17: stop
    (98.7783, 2.9356, (1.98612, 16.5)),
    (-98.5867, 0.5591, None),
    (-60.9844, 1.1, (1.68948, 31)),  # 20
    (28.7132, 9.8659, None),
    (162.5585, 10.0, (1.76801, 49.2)),
    (-29.9345, 0.4791, None),
    (-100.8859, 3.0, (1.85451, 25.2)),
    (37.2026, 0.01, (1.56732, 42.8)),  # 25
    (37.2026, 10.0, (1.4586, 90.2)),
    (1214.7819, 15.8, None),
    (INF, 1.8, (1.5168, 64.2)),
    (INF, 1.5, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    3: (0.0, 5.59949e-05, -2.59502e-07, 9.67356e-10, -1.73257e-12, 0.0),
    4: (0.0, 5.14597e-05, -2.98651e-07, 5.89498e-10, 8.4857e-13, -1.2811e-14),
    11: (0.0, 2.03064e-05, 7.18983e-08, 9.13336e-10, -5.15473e-12, 1.8916e-14),
    12: (0.0, 4.20573e-05, 6.17012e-08, 1.98129e-09, -1.27618e-11, 5.9842e-14),
    20: (0.0, 8.73798e-06, -1.03852e-07, 6.78746e-10, -1.71434e-12, 0.0),
    21: (0.0, 1.00306e-05, -8.76378e-08, 5.24669e-10, -1.49547e-12, 0.0),
    22: (0.0, 2.2435e-06, 5.34595e-08, 5.13254e-11, -5.65956e-14, -3.26968e-17),
    23: (0.0, 1.4783e-05, 2.42231e-08, 1.10549e-10, -7.71866e-14, 8.45625e-16),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US12754396B2/example-3")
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
# From surface 27, the last one with power.
out["bf"] = paraxial_focus(lens) + sum(thickness for _, thickness, _ in ROWS[26:-1])
out["ih"] = chief_ray_height(lens)
print(json.dumps(out))
