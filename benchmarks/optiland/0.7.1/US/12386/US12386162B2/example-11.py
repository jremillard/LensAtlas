"""US12386162B2/example-11: camera lens, 12 elements, 37.63 mm, f/1.85. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 13
EPD = 37.63 / 1.85
HALF_FIELD = 30.0

ROWS = [  # radius, thickness, (index, Abbe number)
    (-662.8316, 3.0, (1.8092, 33.6)),  # 1
    (33.87219, 9.404, None),
    (-109.33916, 3.0, (1.48749, 70.4)),
    (89.77072, 4.0, (1.94595, 18)),
    (317.57072, 1.945, None),  # 5
    (44.26915, 8.5, (1.48749, 70.4)),
    (-112.47821, 3.972, None),
    (41.20576, 6.5, (1.804, 46.6)),
    (-255.27183, 0.2, None),
    (26.75656, 9.0, (1.59319, 67.9)),  # 10
    (-57.15784, 1.5, (1.6727, 32.2)),
    (17.14008, 5.399, None),
    (INF, 11.387, None),  # 13: stop
    (INF, 3.0, None),
    (-21.57444, 1.0, (1.6727, 32.2)),  # 15
    (-1291.1457, 0.2, None),
    (157.44017, 4.5, (1.77377, 47.2)),
    (-44.84339, 0.2, None),
    (155.77289, 9.0, (1.59319, 67.9)),
    (-25.32306, 3.456, None),  # 20
    (71.98835, 3.0, (1.94595, 18)),
    (81.46254, 6.736, None),
    (-41.56282, 1.5, (1.64769, 33.7)),
    (-168.89768, 7.0, None),
    (INF, 1.6, (1.5168, 64.1)),  # 25
    (INF, 1.0, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10
    8: (0.0, -1.90145e-06, -9.52591e-10, -1.08708e-12, -6.77034e-16),
    17: (0.0, 6.23513e-06, -1.23942e-08, 3.34827e-11, -3.01713e-13),
    18: (0.0, 1.88293e-05, 1.24857e-08, 2.84962e-11, -3.23051e-13),
    23: (0.0, 5.43854e-06, -1.52554e-08, 0.0, 0.0),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US12386162B2/example-11")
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
# From surface 24, the last one with power.
out["bf"] = paraxial_focus(lens) + sum(thickness for _, thickness, _ in ROWS[23:-1])
out["ih"] = chief_ray_height(lens)
print(json.dumps(out))
