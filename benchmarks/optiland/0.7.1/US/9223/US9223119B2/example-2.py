"""US9223119B2/example-2: camera lens, 11 elements, 18.58 mm, f/3.26. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 10
EPD = 18.58 / 3.26
HALF_FIELD = 36.32

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, 2.5, None),  # 1
    (32.389, 1.6, (1.91082, 35.3)),
    (15.821, 7.22, None),
    (-8566.34, 1.2, (1.83481, 42.7)),
    (28.799, 1.0, None),  # 5
    (24.252, 3.9, (1.84666, 23.9)),
    (114.314, 33.55, None),
    (13.986, 1.56, (1.48749, 70.2)),
    (21.485, 4.0, None),
    (INF, 1.0, None),  # 10: stop
    (34.559, 1.96, (1.58313, 59.4)),
    (-234.073, 1.0, None),
    (-62.991, 1.0, (1.84666, 23.9)),
    (20.007, 4.26, (1.72342, 38)),
    (-19.37, 5.3, None),  # 15
    (129.521, 1.59, (1.92286, 20.9)),
    (-37.438, 1.0, (1.72342, 38)),
    (17.445, 3.84, None),
    (19.603, 4.4, (1.6968, 55.5)),
    (-23.252, 1.0, (1.60342, 38)),  # 20
    (18.262, 20.94, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    11: (1.05166, -1.15232e-04, -8.72019e-07, -2.524e-08, 1.76995e-10, 7.57582e-13),
    12: (-3516.07, -6.03318e-05, -2.89476e-07, -2.78464e-08, 2.32353e-10, 3.41924e-13),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US9223119B2/example-2")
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
