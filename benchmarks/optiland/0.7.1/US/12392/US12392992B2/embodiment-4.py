"""US12392992B2/embodiment-4: wide-angle lens, 8 elements, 5.319 mm, f/1.44. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 7
EPD = 5.319 / 1.44
HALF_FIELD = 62.0

ROWS = [  # radius, thickness, (index, Abbe number)
    (4.8578, 1.6966, (1.81055, 41.1)),  # 1
    (2.6862, 3.1061, None),
    (-27.9306, 0.6092, (1.70154, 41.2)),
    (8.5098, 1.1645, None),
    (10.3243, 4.1278, (1.95375, 32.3)),  # 5
    (-17.1578, 2.3535, None),
    (INF, 0.2371, None),  # 7: stop
    (71.0055, 4.4556, (1.59282, 68.6)),
    (-4.4585, 0.005, (1.56732, 42.8)),
    (-4.4585, 0.6585, (1.92286, 20.9)),  # 10
    (-8.9471, 0.5317, None),
    (9.8382, 4.9991, (1.8042, 46.5)),
    (-17.3689, 1.2438, None),
    (-10.6875, 2.2095, (1.80518, 25.5)),
    (-69.2891, 2.467733, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    1: (-0.460947, -1.94353e-03, -1.08387e-04, 4.91796e-06, -9.02563e-08, 4.53987e-10),
    2: (-0.990859, -1.56624e-03, -2.34822e-04, 1.77182e-05, -3.45447e-07, 0.0),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US12392992B2/embodiment-4")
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
