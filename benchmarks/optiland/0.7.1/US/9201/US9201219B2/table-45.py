"""US9201219B2/table-45: camera lens, 10 elements, 88.55 mm, f/2.88. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 9
EPD = 88.55 / 2.88
HALF_FIELD = 21.6

ROWS = [  # radius, thickness, (index, Abbe number)
    (1351.161, 2.5, (1.63854, 55.5)),  # 1
    (47.061, 21.2, None),
    (65.007, 6.65, (1.8042, 46.5)),
    (334.047, 4.21, None),
    (65.288, 6.01, (1.59282, 68.6)),  # 5
    (-259.126, 12.78, None),
    (-319.084, 2.0, (1.618, 63.4)),
    (99.906, 5.69, None),
    (INF, 5.85, None),  # 9: stop
    (-49.185, 1.4, (1.8061, 33.3)),  # 10
    (60.987, 7.99, (1.497, 81.6)),
    (-40.93, 0.25, None),
    (61.777, 5.18, (1.80139, 45.5)),
    (-191.077, 5.68, None),
    (-114.378, 1.5, (1.54814, 45.8)),  # 15
    (63.756, 5.08, None),
    (911.791, 5.51, (1.8042, 46.5)),
    (-49.104, 4.22, None),
    (-45.079, 1.45, (1.48749, 70.4)),
    (-267.36, 71.706311, None),  # 20
]

ASPHERES = {  # surface: K, A4
    14: (0.0, 1.013e-06),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US9201219B2/table-45")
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
