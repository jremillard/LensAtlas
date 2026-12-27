"""US8670194B2/embodiment-10: camera lens, 8 elements, 14.49 mm, f/2.58. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 7
EPD = 14.49 / 2.58
HALF_FIELD = 37.1889

ROWS = [  # radius, thickness, (index, Abbe number)
    (24.0531, 0.5, (1.65308, 58.3)),  # 1
    (7.2806, 2.18, None),
    (55.6514, 0.5, (1.59789, 61.6)),
    (13.1823, 0.2, None),
    (8.7213, 2.7556, (1.80422, 46.5)),  # 5
    (-95.3257, 1.1055, None),
    (INF, 4.7414, None),  # 7: stop
    (-5.2693, 0.5, (1.72218, 28.1)),
    (-43.909, 0.01, (1.56732, 42.8)),
    (-43.909, 2.3931, (1.772, 50)),  # 10
    (-6.5063, 2.034, None),
    (30.561, 3.6102, (1.59, 59)),
    (-13.8265, 1.2, None),
    (-29.799, 0.7, (1.689, 31)),
    (INF, 14.469619, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, A8, A10
    11: (0.0, 2.44e-04, -9.62e-07, 1.11e-07, 3.72e-09),
    12: (0.0, 1.25e-04, -6.25e-06, 8.97e-08, -4.04e-10),
    13: (0.0, 2.18e-04, -7.76e-06, 9.95e-08, -3.61e-10),
    14: (0.0, 1.6e-04, -6.6e-06, 1.07e-07, -6.59e-10),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US8670194B2/embodiment-10")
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
