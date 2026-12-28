"""US12791842B2/example-3: camera lens, 10 elements, 28.805 mm, f/2.07. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 8
EPD = 28.805 / 2.07
HALF_FIELD = 37.27

ROWS = [  # radius, thickness, (index, Abbe number)
    (40.41078, 1.0, (1.48749, 70.31)),  # 1
    (16.22403, 3.6, None),
    (-70.24185, 1.3, (1.82115, 24.06)),
    (148.16663, 0.2, None),
    (20.51937, 4.0, (1.883, 40.66)),  # 5
    (-32.92528, 1.1, (1.5927, 35.27)),
    (65.09547, 2.0, None),
    (INF, 4.0, None),  # 8: stop
    (44.7511, 3.3, (2.001, 29.12)),
    (-20.22294, 0.8, (1.7552, 27.57)),  # 10
    (61.74745, 4.4, None),
    (-12.31509, 0.9, (1.84666, 23.8)),
    (-49.27479, 0.2, None),
    (-1190.5497, 6.3, (1.76802, 49.23)),
    (-19.49783, 3.5, None),  # 15
    (76.50071, 4.7, (1.77377, 47.18)),
    (-42.68869, 4.6, None),
    (-34.74758, 1.2, (1.64769, 33.73)),
    (714.84773, 10.0, None),
    (INF, 1.6, (1.5168, 63.88)),  # 20
    (INF, 0.800082, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (0.0, -3.81302e-05, 1.79518e-07, 0.0, 0.0),
    4: (0.0, -2.3236e-05, 2.17814e-07, 2.83578e-10, 0.0),
    15: (0.0, -3.48371e-06, 1.39242e-08, 1.83753e-10, 2.97697e-13),
    17: (0.0, 2.81807e-05, -1.57952e-08, 4.54301e-11, -1.20045e-13),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US12791842B2/example-3")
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
