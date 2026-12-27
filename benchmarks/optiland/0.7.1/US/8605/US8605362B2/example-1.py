"""US8605362B2/example-1: camera lens, 20 elements, 10.3 mm, f/4.6. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 22
EPD = 10.3 / 4.6
HALF_FIELD = 39.15

ROWS = [  # radius, thickness, (index, Abbe number)
    (74.1356, 1.8, (1.85026, 32.35)),  # 1
    (36.0351, 7.0, (1.49782, 82.51)),
    (3038.1597, 0.1, None),
    (36.3362, 5.0, (1.729157, 54.66)),
    (170.0064, 0.8, None),  # 5
    (159.7676, 1.0, (1.816, 46.62)),
    (11.1111, 5.757, None),
    (-57.3031, 0.8, (1.816, 46.62)),
    (32.0791, 0.202, None),
    (18.8298, 4.0, (1.84666, 23.78)),  # 10
    (-127.9381, 0.317, None),
    (-90.0599, 1.0, (1.816, 46.62)),
    (41.7316, 28.052, None),
    (22.5107, 0.8, (1.834, 37.16)),
    (12.0861, 2.5, (1.603001, 65.46)),  # 15
    (-69.171, 1.0, None),
    (864.1596, 1.0, (1.85026, 32.35)),
    (16.8557, 2.2, (1.603001, 65.46)),
    (-47.4738, 0.1, None),
    (24.2921, 1.8, (1.729157, 54.66)),  # 20
    (-67.1681, 1.0, None),
    (INF, 0.855, None),  # 22: stop
    (-43.6868, 0.8, (1.834807, 42.72)),
    (22.6901, 0.8, None),
    (-25.0831, 0.8, (1.834807, 42.72)),  # 25
    (11.71, 1.8, (1.84666, 23.78)),
    (-48.7106, 16.081, None),
    (24.1884, 2.5, (1.49782, 82.51)),
    (-58.4609, 0.2, None),
    (40.9485, 1.0, (1.834807, 42.72)),  # 30
    (15.4156, 3.5, (1.49782, 82.51)),
    (-46.0872, 8.564, None),
    (28.3973, 2.5, (1.49782, 82.51)),
    (-123.1319, 3.765, None),
    (-20.5259, 1.0, (1.84666, 23.78)),  # 35
    (-54.7499, 18.286681, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10
    6: (-21.0, 4.26826e-06, -9.97395e-09, 1.52813e-11, -3.70867e-14),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US8605362B2/example-1")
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
