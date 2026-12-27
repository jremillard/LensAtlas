"""US9110231B2/embodiment-1: camera lens, 9 elements, 1 mm, f/2.09. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 7
EPD = 1 / 2.09
HALF_FIELD = 43.7315

ROWS = [  # radius, thickness, (index, Abbe number)
    (1.4277, 0.0515, (1.525, 70.3)),  # 1
    (0.5451, 0.4915, None),
    (-1.6221, 0.0344, (1.56732, 42.8)),
    (-19.341, 0.0043, None),
    (1.0128, 0.2255, (1.8042, 46.5)),  # 5
    (-2.8865, 0.0644, None),
    (INF, 0.1074, None),  # 7: stop
    (-1.9514, 0.043, (1.684, 31.3)),
    (0.4421, 0.3165, (1.91082, 35.2)),
    (-1.7319, 0.2062, None),  # 10
    (-0.7026, 0.0473, (2.00178, 19.3)),
    (71.0473, 0.1411, (1.8042, 46.5)),
    (-1.0967, 0.1495, None),
    (5.8979, 0.2577, (2.00069, 25.5)),
    (-1.3535, 0.1678, None),  # 15
    (-1.1587, 0.0515, (1.80518, 25.5)),
    (-3.8054, 0.471444, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    2: (0.0, 2.76459e-04, 3.09254e-01, -3.54627e+00, 1.26107e+01, 1.74223e+00),
    8: (0.0, -2.66915e-01, 2.45018e+00, -4.57864e+01, 3.24551e+02, -1.16477e+03),
    11: (0.0, -1.07541e+00, 6.37889e+00, -2.05439e+02, 1.8208e+03, -8.1235e+03),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US9110231B2/embodiment-1")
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
