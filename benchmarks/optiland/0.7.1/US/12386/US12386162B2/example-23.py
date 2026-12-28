"""US12386162B2/example-23: camera lens, 11 elements, 51.08 mm, f/1.86. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 11
EPD = 51.08 / 1.86
HALF_FIELD = 23.0

ROWS = [  # radius, thickness, (index, Abbe number)
    (-52.31571, 2.5, (1.6727, 32.2)),  # 1
    (167.47695, 3.5, (1.94595, 18)),
    (223.17328, 4.121, None),
    (-82.0739, 4.0, (1.72916, 54.6)),
    (-45.42951, 0.1, None),  # 5
    (38.12626, 6.0, (1.804, 46.6)),
    (-3600.2835, 1.699, None),
    (27.04928, 5.0, (1.59319, 67.9)),
    (41.33566, 1.5, (1.64769, 33.7)),
    (20.6876, 5.718, None),  # 10
    (INF, 12.216, None),  # 11: stop
    (-22.93194, 2.5, (1.497, 81.6)),
    (-17.98615, 0.5, None),
    (-17.23374, 1.1, (1.6727, 32.2)),
    (-49.04852, 1.5, None),  # 15
    (279.7574, 6.0, (1.75501, 51.2)),
    (-26.0059, 7.322, None),
    (-221.46549, 2.5, (1.94595, 18)),
    (-230.39803, 0.0, None),
    (INF, 10.724, None),  # 20
    (-38.50025, 1.9, (1.64769, 33.7)),
    (-110.45885, 7.0, None),
    (INF, 1.6, (1.5168, 63.9)),
    (INF, 1.0, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10
    6: (0.0, -1.19548e-06, -9.73538e-10, 3.0315e-12, -5.31839e-15),
    16: (0.0, -1.22099e-06, -9.91302e-09, 8.68866e-11, -1.19726e-13),
    17: (0.0, 5.66916e-06, 2.7245e-09, -8.54602e-12, 1.63651e-13),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US12386162B2/example-23")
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
# From surface 22, the last one with power.
out["bf"] = paraxial_focus(lens) + sum(thickness for _, thickness, _ in ROWS[21:-1])
out["ih"] = chief_ray_height(lens)
print(json.dumps(out))
