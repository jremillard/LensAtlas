"""US12386162B2/example-4: camera lens, 14 elements, 51.6 mm, f/1.85. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 12
EPD = 51.6 / 1.85
HALF_FIELD = 23.0

ROWS = [  # radius, thickness, (index, Abbe number)
    (-49.34582, 1.8, (1.64769, 33.7)),  # 1
    (46.34338, 4.852, (1.94595, 18)),
    (88.17135, 2.83, None),
    (-385.68443, 6.805, (1.755, 52.3)),
    (-55.81519, 0.1, None),  # 5
    (32.37146, 0.3, (1.56093, 36.6)),
    (34.7866, 6.291, (1.755, 52.3)),
    (3421.8081, 0.2, None),
    (34.21341, 7.021, (1.59319, 67.9)),
    (-76.80721, 1.5, (1.64769, 33.7)),  # 10
    (20.90542, 5.045, None),
    (INF, 10.336, None),  # 12: stop
    (INF, 2.7, None),
    (-23.99823, 1.1, (1.64769, 33.7)),
    (814.45031, 0.2, None),  # 15
    (93.44777, 5.1, (1.804, 46.6)),
    (-40.16052, 0.152, (1.56093, 36.6)),
    (-34.60672, 3.204, None),
    (-128.30142, 6.4, (1.49782, 82.6)),
    (-26.31276, 2.5, None),  # 20
    (-78.26552, 2.798, (1.94595, 18)),
    (-44.00653, 2.232, None),
    (-46.73961, 2.0, (1.64769, 33.7)),
    (-150.55235, 2.958, None),
    (-40.0, 1.9, (1.64769, 33.7)),  # 25
    (-179.87126, 10.5, None),
    (INF, 1.6, (1.5168, 64.1)),
    (INF, 0.999, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10
    6: (0.0, -1.82369e-06, -1.73726e-09, 2.00735e-12, -4.327e-15),
    18: (0.0, 1.61711e-05, 1.10899e-08, 3.81964e-11, -1.19949e-13),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US12386162B2/example-4")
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
# From surface 26, the last one with power.
out["bf"] = paraxial_focus(lens) + sum(thickness for _, thickness, _ in ROWS[25:-1])
out["ih"] = chief_ray_height(lens)
print(json.dumps(out))
