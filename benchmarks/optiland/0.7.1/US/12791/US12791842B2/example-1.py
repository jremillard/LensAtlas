"""US12791842B2/example-1: camera lens, 9 elements, 28.819 mm, f/2.87. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 4
EPD = 28.819 / 2.87
HALF_FIELD = 37.317

ROWS = [  # radius, thickness, (index, Abbe number)
    (-60.48802, 0.7, (1.5927, 35.27)),  # 1
    (11.61464, 3.1, (1.85135, 40.13)),
    (561.56916, 1.0, None),
    (INF, 3.85, None),  # 4: stop
    (35.5, 2.5, (2.001, 29.12)),  # 5
    (-14.64116, 0.7, (1.72825, 28.38)),
    (30.24772, 3.95, None),
    (-9.76003, 0.9, (1.84666, 23.8)),
    (-30.93498, 0.2, None),
    (INF, 6.3, (1.7725, 49.62)),  # 10
    (-17.91507, 0.1, (1.56093, 36.64)),
    (-17.0, 4.3, None),
    (414.76419, 5.1, (1.80139, 45.46)),
    (-27.47335, 3.7, None),
    (-34.0, 1.1, (1.6727, 32.19)),  # 15
    (500.0, 10.04, None),
    (INF, 1.6, (1.5168, 63.88)),
    (INF, 0.859803, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    3: (0.0, 1.25556e-05, 1.12657e-07, 0.0, -5e-12, 0.0),
    12: (0.0, 2.167e-05, -5.98193e-08, 8.7925e-10, -1.62238e-12, 4.0802e-15),
    14: (0.0, 1.90302e-05, 5.11786e-08, -1.22839e-10, 1.54556e-13, -5.3811e-17),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US12791842B2/example-1")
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
