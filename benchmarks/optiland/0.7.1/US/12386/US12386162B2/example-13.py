"""US12386162B2/example-13: camera lens, 13 elements, 36.52 mm, f/1.85. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 13
EPD = 36.52 / 1.85
HALF_FIELD = 30.6

ROWS = [  # radius, thickness, (index, Abbe number)
    (-344.23276, 3.0, (1.71736, 29.6)),  # 1
    (31.47663, 8.864, None),
    (-5197.945, 3.0, (1.48749, 70.3)),
    (59.50193, 4.0, (1.94595, 18)),
    (141.00357, 0.152, None),  # 5
    (49.20783, 7.5, (1.603, 65.4)),
    (-563.87665, 4.981, None),
    (39.1148, 6.0, (1.7725, 49.6)),
    (-139.68211, 0.427, None),
    (28.58681, 8.0, (1.59319, 67.9)),  # 10
    (-50.0637, 1.5, (1.6727, 32.2)),
    (19.18437, 5.399, None),
    (INF, 6.346, None),  # 13: stop
    (INF, 3.0, None),
    (-22.50724, 1.0, (1.6727, 32.2)),  # 15
    (-81.31951, 0.549, None),
    (-74.31824, 3.0, (1.77377, 47.2)),
    (-35.67165, 0.203, None),
    (180.93759, 5.0, (1.59319, 67.9)),
    (-43.85092, 0.5, None),  # 20
    (-132.62507, 6.0, (1.59319, 67.9)),
    (-29.07561, 0.549, None),
    (317.64282, 3.0, (1.94595, 18)),
    (314.90339, 6.932, None),
    (-26.84153, 1.5, (1.64769, 33.7)),  # 25
    (-77.55848, 7.0, None),
    (INF, 1.6, (1.5168, 64.1)),
    (INF, 1.0, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10
    8: (0.0, -1.59558e-06, -1.6118e-09, 2.67206e-12, -4.02129e-15),
    17: (0.0, -1.62012e-05, -2.42502e-08, 1.25145e-10, -1.02694e-12),
    25: (0.0, 7.25982e-06, 1.79235e-08, -4.70327e-11, 2.68072e-14),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US12386162B2/example-13")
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
# From surface 26, the last one with power.
out["bf"] = paraxial_focus(lens) + sum(thickness for _, thickness, _ in ROWS[25:-1])
out["ih"] = chief_ray_height(lens)
print(json.dumps(out))
