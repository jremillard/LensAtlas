"""US10718930B2/embodiment-2: wide-angle lens, 13 elements, 18.52 mm, f/1.31. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 17
EPD = 18.52 / 1.31
HALF_FIELD = 49.44

ROWS = [  # radius, thickness, (index, Abbe number)
    (243.506, 2.32, (1.61881, 63.9)),  # 1
    (23.259, 18.73, None),
    (-71.369, 1.88, (1.804, 46.6)),
    (53.25, 1.83, None),
    (96.579, 1.55, (1.89286, 20.4)),  # 5
    (31.82, 9.12, (1.6727, 32.1)),
    (-358.338, 0.38, None),
    (41.332, 8.62, (2.001, 29.1)),
    (-101.071, 4.6, None),
    (94.263, 4.99, (1.95375, 32.3)),  # 10
    (-53.514, 1.5, (1.5927, 35.3)),
    (21.145, 5.85, None),
    (-97.33, 1.3, (1.816, 46.6)),
    (78.765, 0.2, None),
    (30.613, 8.93, (1.53775, 74.7)),  # 15
    (-39.236, 1.77, None),
    (INF, 6.47, None),  # 17: stop
    (-26.049, 7.55, (1.53775, 74.7)),
    (-15.799, 1.28, (2.0033, 28.3)),
    (-53.733, 0.24, None),  # 20
    (87.041, 11.11, (1.55032, 75.5)),
    (-29.957, 0.19, None),
    (-261.673, 6.56, (1.8208, 42.7)),
    (-36.349, 38.97, None),
]

ASPHERES = {  # surface: K, A3, A4, ... A16
    1: (-288.243, 2.53918e-04, -5.60715e-05, 1.05587e-05, -1.30023e-06, 1.13235e-07, -6.65573e-09, 2.44328e-10, -4.42776e-12, -2.15463e-14, 2.49515e-15, -2.05118e-17, -9.49586e-19, 2.35592e-20, -1.63526e-22),
    2: (0.0, -5.25304e-07, 1.58036e-05, -4.51676e-06, 3.83224e-07, -1.429e-08, 1.79558e-10, 0.0, 9.10642e-14, 0.0, -1.62442e-16, 0.0, 5.014e-20, 0.0, 0.0),
    8: (-4.65362, -3.58049e-05, 1.58079e-05, -3.49377e-06, 5.95434e-07, -6.64222e-08, 3.9689e-09, -3.41335e-11, -8.41371e-12, 2.7568e-14, 4.44778e-14, -1.95609e-15, -1.8048e-17, 2.79012e-18, -4.79825e-20),
    23: (0.0, 0.0, -9.57123e-06, 0.0, -1.56569e-09, 0.0, -2.48776e-12, 0.0, -8.81513e-15, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US10718930B2/embodiment-2")
lens.surfaces.add(index=0, thickness=INF)
for i, (radius, thickness, glass) in enumerate(ROWS, start=1):
    extra = {}
    if i in ASPHERES:
        conic, *terms = ASPHERES[i]
        extra = {
            "surface_type": "odd_asphere",
            "conic": conic,
            "coefficients": [0.0, 0.0, *terms],  # starts with r^1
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
