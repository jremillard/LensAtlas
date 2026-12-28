"""US12724252B2/example-5: wide-angle lens, 9 elements, 18.4 mm, f/5.71. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 7
EPD = 18.4 / 5.71
HALF_FIELD = 49.998

ROWS = [  # radius, thickness, (index, Abbe number)
    (-281.384, 1.0, (1.72916, 54.61)),  # 1
    (9.554, 0.05, (1.56093, 36.64)),
    (6.796, 2.869, None),
    (13.179, 2.3, (1.90265, 35.72)),
    (35.513, 8.428, None),  # 5
    (INF, 1.0, None),
    (INF, 0.7, None),  # 7: stop
    (6.899, 3.043, (1.496997, 81.61)),
    (-42.666, 0.476, None),
    (15.768, 1.421, (1.531131, 55.75)),  # 10
    (16.691, 0.7, None),
    (-25.255, 2.16, (1.496997, 81.61)),
    (-6.778, 0.9, (1.882023, 37.22)),
    (-20.575, 7.745, None),
    (-10.893, 1.2, (1.882023, 37.22)),  # 15
    (-15.024, 4.127, None),
    (111.885, 2.987, (1.95375, 32.33)),
    (-182.14, 8.598791, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (-0.52, -7.8376e-05, -1.0021e-06, 4.2191e-09, -2.0788e-10),
    10: (0.0, -5.5094e-04, -3.036e-06, 6.0886e-08, 3.2465e-08),
    11: (0.0, -8.356e-04, -8.8381e-06, 1.6661e-07, 7.8627e-08),
    14: (0.0, 5.8322e-04, 1.2048e-05, 2.4869e-07, -1.0244e-08),
    15: (0.0, 3.4821e-04, -2.5826e-06, 1.3777e-08, -1.0716e-10),
    16: (0.0, 3.0694e-04, -2.1817e-06, 4.7344e-09, -5.5702e-12),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US12724252B2/example-5")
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
