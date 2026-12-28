"""US9791678B2/example-3: camera lens, 13 elements, 18.5 mm, f/4.1. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 12
EPD = 18.5 / 4.1
HALF_FIELD = 39.11

ROWS = [  # radius, thickness, (index, Abbe number)
    (53.1301, 2.0, (1.84666, 23.78)),  # 1
    (34.4788, 4.0, (1.755, 52.29)),
    (-1592.1864, 2.27464, None),
    (130.1252, 1.0, (1.816, 46.63)),
    (11.593, 3.0, None),  # 5
    (-40.3914, 1.0, (1.816, 46.63)),
    (17.5015, 0.5, None),
    (14.9985, 3.0, (1.85026, 32.35)),
    (-19.3436, 0.2, None),
    (-21.6269, 1.0, (1.755, 52.29)),  # 10
    (42.891, 10.81496, None),
    (INF, 0.528, None),  # 12: stop
    (13.7052, 2.0, (1.5168, 64.12)),
    (132.6864, 0.066, None),
    (12.2707, 3.0, (1.49782, 82.56)),  # 15
    (-22.2725, 1.0, (1.85026, 32.35)),
    (35.8394, 3.26792, None),
    (-84.5308, 2.0, (1.755, 52.29)),
    (-19.7674, 1.0, (1.51823, 58.89)),
    (-45.5513, 0.1, None),  # 20
    (13.3653, 2.0, (1.5168, 64.12)),
    (28.4375, 1.0, None),
    (60.0, 1.0, (1.5168, 64.12)),
    (22.2132, 26.253242, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10
    5: (-0.3176, 7.4541e-05, 7.51234e-07, -1.55086e-08, 5.32599e-10),
    23: (-195.6, -1.37031e-04, -4.64625e-06, 5.56028e-08, -5.34034e-10),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US9791678B2/example-3")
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
