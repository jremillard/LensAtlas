"""US11256062B2/example-4: telephoto lens, 17 elements, 109.58 mm, f/2.92. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 13
EPD = 109.58 / 2.92
HALF_FIELD = 11.17

ROWS = [  # radius, thickness, (index, Abbe number)
    (79.793, 5.27, (1.497, 81.5)),  # 1
    (-312.91, 0.15, None),
    (57.058, 5.24, (1.76385, 48.5)),
    (-864.124, 1.6, (1.85478, 24.8)),
    (64.788, 0.14, None),  # 5
    (44.013, 5.52, (1.4971, 81.6)),
    (-177.556, 1.19, None),
    (151.443, 1.1, (1.72916, 54.7)),
    (30.762, 4.86, None),
    (-84.909, 1.1, (1.59349, 67)),  # 10
    (39.902, 2.6, (1.95906, 17.5)),
    (77.076, 23.3, None),
    (INF, 1.62, None),  # 13: stop
    (233.437, 1.93, (1.43387, 95.1)),
    (-1499.976, 28.81, None),  # 15
    (311.326, 5.5, (1.43875, 94.7)),
    (-34.375, 1.2, (1.90043, 37.4)),
    (-48.4, 19.57, None),
    (177.221, 5.95, (1.43387, 95.1)),
    (-61.557, 0.0, None),  # 20
    (116.103, 5.6, (1.55032, 75.5)),
    (-81.684, 1.0, (2.0509, 26.9)),
    (-169.142, 15.55, None),
    (-105.477, 3.73, (2.00069, 25.5)),
    (-47.37, 1.3, (1.497, 81.5)),  # 25
    (151.951, 4.32, None),
    (-42.369, 1.5, (1.72916, 54.7)),
    (111.159, 0.15, None),
    (48.618, 4.0, (1.43875, 94.7)),
    (90.968, 21.2, None),  # 30
]

ASPHERES = {  # surface: K, A4, A6, A8, A10
    6: (0.0, -5.55343e-07, -5.08149e-10, 1.5036e-12, -5.65017e-15),
    7: (0.0, 2.62452e-06, -1.41166e-09, 6.43676e-13, -2.18295e-15),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US11256062B2/example-4")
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
