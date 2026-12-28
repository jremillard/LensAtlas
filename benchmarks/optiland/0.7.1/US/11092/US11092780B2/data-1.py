"""US11092780B2/data-1: camera lens, 15 elements, 83 mm, f/1.24. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 12
EPD = 83 / 1.24
HALF_FIELD = 14.61

ROWS = [  # radius, thickness, (index, Abbe number)
    (98.275, 4.07, (1.80809, 22.8)),  # 1
    (151.142, 0.4, None),
    (63.222, 14.28, (1.497, 81.5)),
    (-341.659, 2.8, (1.65412, 39.7)),
    (58.534, 16.39, None),  # 5
    (46.793, 9.64, (1.76385, 48.5)),
    (185.232, 0.4, None),
    (45.601, 7.74, (1.59522, 67.7)),
    (124.419, 4.63, None),
    (91.507, 2.0, (1.85478, 24.8)),  # 10
    (29.71, 10.32, None),
    (INF, 5.9, None),  # 12: stop
    (-55.801, 1.49, (1.66565, 35.6)),
    (57.838, 1.0, (1.60401, 29.8)),
    (83.214, 9.22, (1.883, 40.8)),  # 15
    (-38.6, 0.58, None),
    (-34.788, 1.58, (1.59551, 39.2)),
    (53.255, 5.82, (1.90043, 37.4)),
    (-174.377, 1.5, None),
    (152.302, 7.9, (1.91082, 35.3)),  # 20
    (-45.905, 1.67, (1.69895, 30.1)),
    (287.993, 5.78, None),
    (-57.669, 1.8, (1.57501, 41.5)),
    (746.66, 1.03, None),
    (157.66, 3.17, (1.91082, 35.3)),  # 25
    (-615.816, 11.68, None),
    (INF, 2.3, (1.51633, 64.1)),
    (INF, 1.0, None),
]

ASPHERES = {  # surface: K, A4, A6, A8
    10: (0.0, -1.77855e-06, 7.81665e-11, 3.38477e-13),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US11092780B2/data-1")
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
# From surface 26, the last one with power, with the plates as thickness / index.
out["bf"] = paraxial_focus(lens) + (
    sum(t / (glass[0] if glass else 1) for _, t, glass in ROWS[25:-1])
)
out["ih"] = chief_ray_height(lens)
print(json.dumps(out))
