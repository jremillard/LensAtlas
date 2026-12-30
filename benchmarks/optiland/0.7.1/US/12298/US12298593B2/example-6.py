"""Camera lens, 12 elements, 34 mm, f/1.85. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 14
EPD = 18.3784

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    2: (-1.0, 1.12877e-05, 7.54278e-09, 3.77786e-11, -8.64032e-14, 2.2683e-16),
    15: (-1.0, -3.85799e-05, -9.55276e-08, 2.0221e-10, -5.21627e-12, 2.2387e-14),
    18: (0.0, 1.16752e-05, -2.00823e-08, 2.86154e-10, -7.78259e-13, 3.4805e-15),
    21: (0.0, 3.63716e-06, -5.43228e-09, 2.25434e-11, -7.54064e-14, 7.7846e-17),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (348.4574, 2.4, 1.50412),  # 1
    (21.4609, 13.4044, None),
    (-105.0871, 4.5427, 1.92286),
    (-64.8044, 3.8789, None),
    (-34.8938, 2.0, 1.632947),  # 5
    (40.3703, 11.1155, 1.83481),
    (-48.0907, 0.2187, None),
    (31.3856, 7.6538, 1.83481),
    (-144.1208, 1.6, 1.657414),
    (31.7227, 5.4302, None),  # 10
    (28.8127, 5.341, 1.49782),
    (INF, 1.2002, 1.713322),
    (55.401, 4.099, None),
    (INF, 9.0459, None),
    (-46.5696, 1.8, 1.728267),  # 15
    (-592.3084, 0.2365, None),
    (51.5274, 10.3228, 1.49782),
    (-18.0668, 3.3432, None),
    (-48.0041, 1.4, 1.593929),
    (55.8143, 2.2498, None),  # 20
    (102.4799, 3.8639, 1.906998),
    (-1000.0, 17.2535, None),
    (INF, 1.6, 1.5168),
    (INF, 0.9835, None),  # 24
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd=EPD, angle=0.0, distance=INF):
    lens = Optic("US12298593B2/example-6")
    lens.surfaces.add(index=0, thickness=distance)
    for i, (radius, thickness, index) in enumerate(table, start=1):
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
            material=IdealMaterial(index) if index else "air",
            is_stop=i == min(STOP, len(table)),
            **extra,
        )
    lens.surfaces.add(index=len(table) + 1)
    lens.set_aperture("EPD", epd)
    lens.fields.set_type("angle")
    lens.fields.add(y=0)
    lens.fields.add(y=angle)
    lens.wavelengths.add(WAVELENGTH, is_primary=True)
    return lens


def focal_length(lens):
    return value(lens.paraxial.f2())


def focus(lens):
    """Paraxial, from the last row of the table."""
    y, u = lens.paraxial.marginal_ray()
    return -value(y[-2]) / value(u[-2])


def chief_ray_height(lens):
    lens.ray_tracer.set_aiming("robust")
    try:
        return abs(value(lens.trace_generic(0, 1, 0, 0, WAVELENGTH).y))
    except ValueError:  # no chief ray found
        return np.nan


out = {}
lens = build(ROWS)
out["f"] = focal_length(lens)
# From surface 22, the last one with power.
out["bf"] = focus(lens) + sum(thickness for _, thickness, _ in ROWS[21:-1])
lens = build(ROWS, angle=34.3817)
out["ih"] = chief_ray_height(lens)
print(json.dumps(out))
