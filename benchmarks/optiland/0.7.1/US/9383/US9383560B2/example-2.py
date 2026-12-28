"""US9383560B2/example-2: camera lens, 15 elements, 1 mm, f/1.6. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1  # not given in the patent
EPD = 1 / 1.6
HALF_FIELD = 35.25

ROWS = [  # radius, thickness, (index, Abbe number)
    (24.7293, 0.2492, (1.491, 57.58)),  # 1: stop
    (8.0491, 0.3683, None),
    (3.5056, 0.1402, (1.497, 81.54)),
    (1.7014, 1.0231, None),
    (-4.4204, 0.1194, (1.71736, 29.52)),  # 5
    (4.1701, 2.4528, None),
    (-28.546, 0.3488, (1.7859, 44.2)),
    (-4.8043, 0.2458, None),
    (4.3319, 0.571, (1.804, 46.57)),
    (20.6393, 0.3561, None),  # 10
    (3.7903, 0.3926, (1.7725, 49.6)),
    (-7.7941, 0.1038, (1.56384, 60.67)),
    (5.1239, 0.681, None),
    (-9.1527, 0.0778, (1.713, 53.87)),
    (4.2137, 1.5162, None),  # 15
    (3.6919, 0.0609, (1.80518, 25.42)),
    (2.1901, 0.0886, None),
    (6.0538, 0.1876, (1.7859, 44.2)),
    (-3.7301, 0.1123, None),
    (-1.628, 0.0919, (1.7552, 27.51)),  # 20
    (2.6041, 0.3733, (1.618, 63.33)),
    (-2.4241, 0.2591, None),
    (6.2392, 0.3115, (1.497, 81.54)),
    (-4.0311, 0.0155, None),
    (20.403, 0.1842, (1.80518, 25.42)),  # 25
    (-16.9989, 0.0755, None),
    (11.0876, 0.3075, (1.713, 53.87)),
    (-4.3545, 0.8666, None),
    (INF, 1.5054, (1.51633, 64.14)),
    (INF, -0.0, None),  # 30
]

ASPHERES = {  # surface: K, A4, A5, ... A15
    1: (78.5057, 1.2883e-02, -1.74738e-03, -1.38027e-04, -4.41232e-04, 3.54506e-05, -5.08269e-06, 2.4811e-06, -2.47203e-06, 1.4459e-06, -1.65578e-07, -1.26581e-07, -1.92618e-08),
    2: (-1.0301301, 3.3376e-03, 3.20858e-04, -3.22425e-04, -5.09826e-04, -3.02024e-04, 1.49182e-04, -3.7533e-06, -4.31846e-06, 4.29205e-07, -1.67813e-07, 1.59429e-07, -5.33404e-08),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US9383560B2/example-2")
lens.surfaces.add(index=0, thickness=INF)
for i, (radius, thickness, glass) in enumerate(ROWS, start=1):
    extra = {}
    if i in ASPHERES:
        conic, *terms = ASPHERES[i]
        extra = {
            "surface_type": "odd_asphere",
            "conic": conic,
            "coefficients": [0.0, 0.0, 0.0, *terms],  # starts with r^1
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
# From surface 28, the last one with power, with the plates as thickness / index.
out["bf"] = paraxial_focus(lens) + (
    sum(t / (glass[0] if glass else 1) for _, t, glass in ROWS[27:-1])
)
out["ih"] = chief_ray_height(lens)
print(json.dumps(out))
