"""US9001440B2/table-9: camera lens, 10 elements, 60.25 mm, f/2.9. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 9
EPD = 60.25 / 2.9
HALF_FIELD = 19.5

ROWS = [  # radius, thickness, (index, Abbe number)
    (229.172, 1.5, (1.8042, 46.5)),  # 1
    (28.742, 3.74, None),
    (27.868, 5.93, (1.8042, 46.5)),
    (-126.789, 0.2, None),
    (30.891, 3.9, (1.72916, 54.7)),  # 5
    (68.656, 1.13, None),
    (-303.885, 1.2, (1.54072, 47.2)),
    (32.914, 5.89, None),
    (INF, 3.0, None),  # 9: stop
    (-24.477, 1.2, (1.6727, 32.2)),  # 10
    (31.658, 4.39, (1.497, 81.6)),
    (-49.563, 0.68, None),
    (60.873, 3.33, (1.8042, 46.5)),
    (-38.41, 3.0, None),
    (154.72, 1.2, (1.59282, 68.6)),  # 15
    (36.933, 4.98, None),
    (-125.739, 3.73, (1.7995, 42.3)),
    (-37.452, 2.65, None),
    (-30.59, 1.2, (1.51742, 52.2)),
    (-95.184, 37.173107, None),  # 20
]

ASPHERES = {  # surface: K, A4, A6
    14: (0.0, 8.142e-06, 7.676e-09),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US9001440B2/table-9")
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
