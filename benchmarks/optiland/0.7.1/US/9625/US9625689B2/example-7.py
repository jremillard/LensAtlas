"""US9625689B2/example-7: camera lens, 15 elements, 30.87 mm, f/1.45. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 20
EPD = 30.87 / 1.45
HALF_FIELD = 35.65

ROWS = [  # radius, thickness, (index, Abbe number)
    (54.0, 2.4, (1.741, 52.67)),  # 1
    (30.057, 11.01, None),
    (296.733, 2.1, (1.7725, 49.6)),
    (47.966, 0.2, (1.55389, 38.09)),
    (42.169, 7.57, None),  # 5
    (-26631.0, 6.84, (1.744, 44.78)),
    (-46.891, 1.3, (1.52599, 53.31)),
    (-139.643, 0.2, None),
    (63.943, 5.5, (1.74806, 50)),
    (5875.968, 5.1, None),  # 10
    (-80.793, 1.3, (1.48749, 70.4)),
    (51.576, 3.05, (1.834, 37.16)),
    (111.029, 6.39, None),
    (39.561, 4.26, (1.6968, 55.52)),
    (122.864, 0.2, None),  # 15
    (38.831, 6.04, (1.6968, 55.52)),
    (-152.489, 0.2, None),
    (214.322, 1.45, (1.61266, 44.46)),
    (24.78, 5.0, None),
    (INF, 5.07, None),  # 20: stop
    (-23.877, 1.3, (1.78472, 25.68)),
    (40.125, 6.0, (1.7725, 49.6)),
    (-68.316, 2.73, None),
    (270.446, 6.0, (1.755, 52.31)),
    (-43.519, 0.2, None),  # 25
    (-92.358, 5.31, (1.7725, 49.61)),
    (-35.52, 38.319551, None),
]

ASPHERES = {  # surface: K, A4, A6, A8
    5: (-1.6789, -4.8179e-07, -9.7831e-10, 1.7375e-13),
    23: (-31.5232, 1.7006e-06, 4.1941e-08, -5.8962e-11),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US9625689B2/example-7")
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
