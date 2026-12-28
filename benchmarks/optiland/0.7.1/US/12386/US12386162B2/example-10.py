"""US12386162B2/example-10: camera lens, 13 elements, 51.61 mm, f/1.85. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 12
EPD = 51.61 / 1.85
HALF_FIELD = 23.0

ROWS = [  # radius, thickness, (index, Abbe number)
    (-47.4842, 2.0, (1.6727, 32.2)),  # 1
    (49.342, 2.9, (1.94595, 18)),
    (105.06869, 2.85, None),
    (-214.61709, 6.65, (1.72916, 54.6)),
    (-47.45376, 0.64, None),  # 5
    (36.92032, 0.1, (1.56093, 36.6)),
    (37.08029, 5.65, (1.804, 46.6)),
    (227.67817, 0.25, None),
    (28.81243, 7.4, (1.59319, 67.9)),
    (-141.32, 1.5, (1.64769, 33.7)),  # 10
    (21.19231, 5.13, None),
    (INF, 10.32, None),  # 12: stop
    (INF, 2.7, None),
    (-23.47056, 1.1, (1.64769, 33.7)),
    (682.91466, 0.2, None),  # 15
    (83.29512, 5.0, (1.77377, 47.2)),
    (-35.02672, 2.57, None),
    (-71.96528, 6.4, (1.49782, 82.6)),
    (-23.20263, 6.4, None),
    (-192.79576, 2.95, (1.94595, 18)),  # 20
    (-65.623, 2.0, (1.64769, 33.7)),
    (-664.5373, 2.909, None),
    (-51.20031, 1.9, (1.64769, 33.7)),
    (INF, 10.5, None),
    (INF, 1.6, (1.5168, 64.1)),  # 25
    (INF, 1.011, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10
    6: (0.0, -4.82693e-07, -2.32147e-10, 1.82978e-12, -1.19713e-15),
    16: (0.0, -2.77465e-07, 1.84476e-08, -7.60811e-11, -2.05509e-13),
    17: (0.0, 1.46947e-05, 2.13572e-08, 8.25934e-11, -6.58549e-13),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US12386162B2/example-10")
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
# From surface 24.
out["bf"] = paraxial_focus(lens) + sum(thickness for _, thickness, _ in ROWS[23:-1])
out["ih"] = chief_ray_height(lens)
print(json.dumps(out))
