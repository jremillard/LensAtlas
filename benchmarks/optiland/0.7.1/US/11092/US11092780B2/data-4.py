"""US11092780B2/data-4: camera lens, 15 elements, 83 mm, f/1.24. Optiland 0.7.1.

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
    (85.893, 5.13, (1.90043, 37.4)),  # 1
    (152.532, 0.4, None),
    (105.018, 10.32, (1.43875, 94.7)),
    (-436.487, 2.8, (1.65412, 39.7)),
    (83.234, 15.17, None),  # 5
    (49.831, 9.34, (1.59522, 67.7)),
    (192.004, 0.4, None),
    (42.117, 9.43, (1.59522, 67.7)),
    (136.933, 5.71, None),
    (81.733, 2.0, (1.72047, 34.7)),  # 10
    (26.954, 10.32, None),
    (INF, 5.33, None),  # 12: stop
    (-53.697, 1.49, (1.6727, 32.1)),
    (69.268, 1.0, (1.53876, 44.7)),
    (116.26, 7.44, (1.883, 40.8)),  # 15
    (-42.531, 1.5, None),
    (-39.099, 1.58, (1.61293, 37)),
    (50.782, 7.03, (1.91082, 35.3)),
    (-116.755, 1.5, None),
    (156.232, 8.34, (1.883, 40.8)),  # 20
    (-45.295, 1.67, (1.64769, 33.8)),
    (132.087, 4.93, None),
    (-57.767, 1.8, (1.59551, 39.2)),
    (412.298, 0.5, None),
    (102.816, 3.82, (1.90043, 37.4)),  # 25
    (-748.949, 11.73, None),
    (INF, 2.3, (1.51633, 64.1)),
    (INF, 1.0, None),
]

ASPHERES = {  # surface: K, A4, A6, A8
    10: (0.0, -2.21529e-06, -6.51574e-11, 1.97966e-13),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US11092780B2/data-4")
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
