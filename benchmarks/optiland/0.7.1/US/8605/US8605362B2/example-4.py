"""US8605362B2/example-4: camera lens, 22 elements, 10.3 mm, f/4.6. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 22
EPD = 10.3 / 4.6
HALF_FIELD = 39.3

ROWS = [  # radius, thickness, (index, Abbe number)
    (102.3091, 2.0, (1.79504, 28.69)),  # 1
    (41.801, 10.4, (1.49782, 82.57)),
    (-1007.6756, 0.1, None),
    (37.6062, 5.15, (1.83481, 42.73)),
    (98.9884, 1.822, None),  # 5
    (99.245, 0.15, (1.55389, 38.09)),
    (94.6723, 1.4, (1.83481, 42.73)),
    (12.0783, 6.0, None),
    (-32.796, 1.0, (1.83481, 42.73)),
    (46.9143, 0.4, None),  # 10
    (25.5606, 3.8, (1.84666, 23.8)),
    (-54.218, 1.0, (1.816, 46.59)),
    (54.1534, 30.318, None),
    (34.7874, 0.8, (1.85026, 32.35)),
    (16.6502, 2.6, (1.618, 63.34)),  # 15
    (-37.1204, 1.2, None),
    (48.7843, 2.6, (1.49782, 82.57)),
    (-18.541, 0.8, (1.85026, 32.35)),
    (-41.7038, 0.3, None),
    (47.8525, 1.6, (1.6968, 55.52)),  # 20
    (-59.5425, 0.5, None),
    (INF, 2.557, None),  # 22: stop
    (-33.1327, 0.8, (1.816, 46.59)),
    (23.8736, 0.7, None),
    (-23.1424, 0.8, (1.816, 46.59)),  # 25
    (16.9872, 2.0, (1.80809, 22.74)),
    (-33.9829, 17.341, None),
    (49.4602, 3.5, (1.58913, 61.18)),
    (-19.7954, 0.1, None),
    (23.4122, 4.4, (1.49782, 82.57)),  # 30
    (-23.4006, 1.0, (1.95, 29.37)),
    (-80.0819, 0.3, None),
    (85.4967, 1.0, (1.883, 40.66)),
    (14.9004, 4.0, (1.51742, 52.2)),
    (-50.2458, 1.45, None),  # 35
    (-30.394, 1.0, (2.00069, 25.46)),
    (-82.9601, 21.672203, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    6: (14.1751, 4.64891e-06, -1.26998e-08, -3.35661e-10, 2.59761e-12, -8.5193e-15, 1.0256e-17),
    29: (0.2313, 1.39795e-05, 3.25121e-08, 0.0, 0.0, 0.0, 0.0),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US8605362B2/example-4")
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
