"""US8704937B2/example-6: wide-angle lens, 4 elements, 2.393 mm, f/2.4. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 2.393 / 2.4
HALF_FIELD = 46.246

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, 0.039, None),  # 1: stop
    (2.295, 0.531, (1.5447, 56.15)),
    (-7.121, 0.305, None),
    (-27.157, 0.309, (1.63469, 23.87)),
    (2.048, 0.14, None),  # 5
    (9.756, 0.933, (1.5447, 56.15)),
    (-0.538, 0.05, None),
    (-1000.0, 0.42, (1.5447, 56.15)),
    (0.625, 1.069, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    2: (-6.6468, -9.8136e-02, 3.9837e-01, -1.5006e+00, 1.307e+00, 0.0, 0.0),
    3: (76.989, -2.8269e-01, 7.3396e-02, -2.2797e-01, 3.0546e-01, 0.0, 0.0),
    4: (90.0, -7.9868e-01, 7.9493e-02, 1.1196e-01, 1.5519e+00, -1.4076e+00, 0.0),
    5: (-22.328, -3.5435e-01, 6.6078e-02, 2.1063e-01, -1.5198e-01, 5.0563e-03, 0.0),
    6: (-90.0, -2.281e-01, 3.7168e-01, -4.2824e-01, 3.4004e-01, -1.2098e-01, 0.0),
    7: (-2.9545, -3.1932e-01, 3.6738e-01, -3.2191e-01, 2.4132e-01, -6.32e-02, 0.0),
    8: (-90.0, 2.0753e-02, -9.0715e-02, 6.7408e-02, -2.8842e-02, 7.41e-03, -8.0302e-04),
    9: (-5.1814, -9.4583e-02, 4.8847e-02, -3.0242e-02, 1.1189e-02, -2.1166e-03, 1.5791e-04),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US8704937B2/example-6")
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


def chief_ray_height(lens):
    try:
        return abs(value(lens.trace_generic(0, 1, 0, 0, WAVELENGTH).y))
    except ValueError:  # no chief ray found
        return np.nan


out = {"f": value(lens.paraxial.f2())}
out["ih"] = chief_ray_height(lens)
print(json.dumps(out))
