"""US8000035B2/example-2: camera lens, 12 elements, 24.7 mm, f/1.44. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 15
EPD = 24.7 / 1.44
HALF_FIELD = 41.17

ROWS = [  # radius, thickness, (index, Abbe number)
    (72.0, 2.6, (1.804, 46.57)),  # 1
    (27.5, 6.2, None),
    (45.0, 2.1, (1.772499, 49.6)),
    (34.1, 0.2, (1.55389, 38.09)),
    (28.6, 7.5, None),  # 5
    (64.43, 1.6, (1.496999, 81.54)),
    (35.37, 7.49, None),
    (56.25, 6.5, (1.90366, 31.31)),
    (-233.35, 8.67, None),
    (-106.99, 1.3, (1.804, 46.57)),  # 10
    (86.24, 0.2, None),
    (35.91, 7.54, (1.816, 46.62)),
    (-56.08, 1.3, (1.86074, 23.06)),
    (-98.62, 9.33, None),
    (INF, 7.0, None),  # 15: stop
    (-20.59, 1.3, (1.84666, 23.78)),
    (48.93, 6.0, (1.79668, 45.34)),
    (-51.58, 2.37, None),
    (-941.51, 5.07, (1.804, 46.57)),
    (-37.73, 0.2, None),  # 20
    (-70.87, 4.92, (1.804, 46.57)),
    (-30.78, 38.093242, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    5: (-1.0, -4.5738e-07, -8.8294e-09, 2.2995e-11, -4.3579e-14, 2.4662e-17),
    18: (0.0192, 1.7173e-05, 1.8979e-08, -3.9056e-11, 0.0, 0.0),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US8000035B2/example-2")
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
