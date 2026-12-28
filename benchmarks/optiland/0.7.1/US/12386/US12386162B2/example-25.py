"""US12386162B2/example-25: camera lens, 9 elements, 50.81 mm, f/1.85. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 9
EPD = 50.81 / 1.85
HALF_FIELD = 23.1

ROWS = [  # radius, thickness, (index, Abbe number)
    (-48.70279, 2.0, (1.6727, 32.2)),  # 1
    (958.65257, 2.567, None),
    (-87.1805, 3.5, (1.72916, 54.6)),
    (-45.33683, 0.1, None),
    (28.25675, 6.5, (1.7725, 49.6)),  # 5
    (735.50092, 0.365, None),
    (28.50942, 2.465, (1.6727, 32.2)),
    (19.47871, 6.238, None),
    (INF, 14.286, None),  # 9: stop
    (-21.86257, 2.0, (1.497, 81.6)),  # 10
    (-18.15776, 0.5, None),
    (-17.46272, 1.1, (1.6727, 32.2)),
    (-78.54612, 0.2, None),
    (259.64263, 6.5, (1.75501, 51.2)),
    (-23.47358, 11.261, None),  # 15
    (45.54867, 2.5, (1.94595, 18)),
    (56.06952, 6.419, None),
    (-49.21248, 1.9, (1.84666, 23.8)),
    (INF, 7.0, None),
    (INF, 1.6, (1.5168, 63.9)),  # 20
    (INF, 1.0, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10
    5: (0.0, -3.06009e-06, -3.83923e-09, 3.08021e-12, -1.31813e-14),
    14: (0.0, -2.38445e-06, -7.07397e-10, 4.93804e-11, -6.99716e-14),
    15: (0.0, 6.0725e-06, 1.41158e-08, -5.03385e-11, 2.68237e-13),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US12386162B2/example-25")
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
# From surface 19.
out["bf"] = paraxial_focus(lens) + sum(thickness for _, thickness, _ in ROWS[18:-1])
out["ih"] = chief_ray_height(lens)
print(json.dumps(out))
