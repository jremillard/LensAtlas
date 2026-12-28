"""US12554178B2/example-2: telephoto lens, 20 elements, 179.86 mm, f/3.6. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 13
EPD = 179.86 / 3.6
HALF_FIELD = 6.86

ROWS = [  # radius, thickness, (index, Abbe number)
    (136.089, 5.05, (1.48749, 70.2)),  # 1
    (-389.025, 2.02, None),
    (72.988, 5.29, (1.497, 81.5)),
    (389.581, 2.03, None),
    (47.577, 7.39, (1.497, 81.5)),  # 5
    (-1571.141, 1.96, (1.73623, 54)),
    (37.966, 44.46, None),
    (38.764, 4.87, (1.497, 81.5)),
    (-1245.436, 0.2, None),
    (73.334, 1.32, (1.74071, 53.5)),  # 10
    (25.419, 4.98, (1.497, 81.5)),
    (2315.989, 2.88, None),
    (INF, 3.07, None),  # 13: stop
    (-156.211, 1.73, (1.8153, 46.8)),
    (38.21, 2.46, None),  # 15
    (-73.964, 1.86, (1.72885, 54.8)),
    (54.561, 3.14, (1.89883, 19.6)),
    (-443.151, 11.26, None),
    (140.17, 1.88, (1.92318, 18.9)),
    (70.989, 1.93, None),  # 20
    (78.105, 1.85, (1.8467, 23.8)),
    (62.149, 6.67, (1.58313, 59.4)),
    (-34.338, 1.83, None),
    (38.026, 8.6, (1.497, 81.5)),
    (-36.702, 1.74, None),  # 25
    (-68.602, 2.94, (1.61671, 37.3)),
    (-39.262, 1.73, (1.58313, 59.4)),
    (22.82, 7.29, None),
    (-54.316, 4.56, (1.49681, 81.8)),
    (66.821, 2.72, None),  # 30
    (41.836, 9.4, (1.65966, 33.2)),
    (-31.91, 6.3, (1.91663, 31.6)),
    (71.441, 0.06, None),
    (41.525, 11.99, (1.52629, 50.6)),
    (813.184, 17.69, None),  # 35
]

ASPHERES = {  # surface: K, A4, A6, A8, A10
    23: (0.0, 1.08438e-05, -1.38407e-08, 2.21357e-11, -1.1339e-14),
    24: (0.0, 3.50524e-06, 7.05381e-09, -3.59642e-11, 7.00151e-14),
    25: (0.0, 8.66648e-06, 1.16632e-09, -2.321e-11, 5.45548e-14),
    28: (0.0, -1.60218e-05, 4.0868e-08, -1.19153e-10, 1.38194e-13),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US12554178B2/example-2")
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
