"""US12386162B2/example-14: camera lens, 13 elements, 36.5 mm, f/1.85. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 13
EPD = 36.5 / 1.85
HALF_FIELD = 30.7

ROWS = [  # radius, thickness, (index, Abbe number)
    (-328.51209, 3.0, (1.71736, 29.6)),  # 1
    (30.62735, 8.724, None),
    (862.45645, 3.0, (1.48749, 70.3)),
    (57.42336, 4.0, (1.94595, 18)),
    (141.6317, 0.1, None),  # 5
    (44.98135, 7.5, (1.603, 65.4)),
    (5539.3174, 5.241, None),
    (41.3481, 6.0, (1.7725, 49.6)),
    (-119.73719, 0.2, None),
    (28.4748, 8.0, (1.59319, 67.9)),  # 10
    (-45.24565, 1.5, (1.6727, 32.2)),
    (19.20206, 5.399, None),
    (INF, 6.366, None),  # 13: stop
    (INF, 3.0, None),
    (-23.51305, 1.0, (1.6727, 32.2)),  # 15
    (-129.15388, 0.457, None),
    (-103.44705, 3.0, (1.77377, 47.2)),
    (-39.20704, 0.417, None),
    (131.40567, 5.0, (1.59319, 67.9)),
    (-48.12075, 0.5, None),  # 20
    (-100.0, 6.0, (1.59319, 67.9)),
    (-26.83541, 0.5, None),
    (102.68371, 3.0, (1.94595, 18)),
    (106.30512, 6.996, None),
    (-28.73049, 1.5, (1.64769, 33.7)),  # 25
    (-98.04242, 7.0, None),
    (INF, 1.6, (1.5168, 64.1)),
    (INF, 1.0, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10
    8: (0.0, -1.74572e-06, -1.86902e-09, 3.70243e-12, -5.65794e-15),
    17: (0.0, -4.49752e-06, -4.35264e-08, 1.70129e-10, -7.71012e-13),
    18: (0.0, 1.06552e-05, 0.0, 0.0, 0.0),
    25: (0.0, 6.97711e-06, 8.30426e-09, -3.04728e-11, -2.65514e-15),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US12386162B2/example-14")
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
