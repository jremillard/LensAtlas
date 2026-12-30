"""US12455430B2/example-9: camera lens, 13 elements, 51.6 mm, f/1.85. Optiland 0.7.1.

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
HALF_FIELD = 22.9

ROWS = [  # radius, thickness, (index, Abbe number)
    (-48.06457, 2.0, (1.6727, 32.2)),  # 1
    (50.03333, 2.861, (1.94595, 18)),
    (105.0, 2.805, None),
    (-226.31231, 6.827, (1.72916, 54.6)),
    (-47.98013, 0.644, None),  # 5
    (36.6491, 0.1, (1.56093, 36.6)),
    (36.85687, 5.622, (1.804, 46.6)),
    (217.9278, 0.2, None),
    (28.49361, 7.332, (1.59319, 67.9)),
    (-161.37986, 1.5, (1.64769, 33.7)),  # 10
    (20.99038, 5.164, None),
    (INF, 10.32, None),  # 12: stop
    (INF, 2.7, None),
    (-23.41799, 1.1, (1.64769, 33.7)),
    (998.77224, 0.2, None),  # 15
    (85.12299, 5.0, (1.77377, 47.2)),
    (-35.29338, 2.485, None),
    (-73.80381, 6.4, (1.49782, 82.6)),
    (-23.23519, 6.356, None),
    (-177.7544, 2.927, (1.94595, 18)),  # 20
    (-63.69645, 2.0, (1.64769, 33.7)),
    (-482.01125, 2.887, None),
    (-50.20764, 1.9, (1.64769, 33.7)),
    (INF, 10.5, None),
    (INF, 1.6, (1.5168, 64.1)),  # 25
    (INF, 1.0, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10
    6: (0.0, -4.74106e-07, -3.40824e-10, 2.15394e-12, -1.54492e-15),
    16: (0.0, -1.95205e-07, 1.94342e-08, -8.61846e-11, -2.07763e-13),
    17: (0.0, 1.47643e-05, 2.08671e-08, 8.44852e-11, -6.9321e-13),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US12455430B2/example-9")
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
# From surface 23, the last one with power, with the plates as thickness / index.
out["bf"] = paraxial_focus(lens) + (
    sum(t / (glass[0] if glass else 1) for _, t, glass in ROWS[22:-1])
)
out["ih"] = chief_ray_height(lens)
print(json.dumps(out))
