"""US9110231B2/embodiment-4: camera lens, 9 elements, 1 mm, f/2.08. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 10
EPD = 1 / 2.08
HALF_FIELD = 43.7166

ROWS = [  # radius, thickness, (index, Abbe number)
    (1.2916, 0.0601, (1.8042, 46.5)),  # 1
    (0.6034, 0.4072, None),
    (-19.3282, 0.0515, (1.525, 70.3)),
    (1.6386, 0.2471, None),
    (1.6411, 0.1279, (2.001, 29.1)),  # 5
    (-5.4728, 0.1705, None),
    (-1.6813, 0.0515, (1.72825, 28.3)),
    (0.8573, 0.254, (1.8042, 46.5)),
    (-1.2649, 0.0799, None),
    (INF, 0.3129, None),  # 10: stop
    (-1.1666, 0.0472, (1.88661, 35)),
    (-5.6524, 0.076, None),
    (-1.5454, 0.0976, (1.8042, 46.5)),
    (-0.827, 0.0043, None),
    (-4.9486, 0.2577, (1.59349, 67)),  # 15
    (-0.6796, 0.0649, None),
    (-2.1982, 0.0515, (1.75211, 25)),
    (12.1236, 1.286368, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    3: (0.0, 3.02183e-03, 1.64274e-01, -9.88142e-01, 3.35704e+00, -4.45227e+00),
    11: (0.0, -1.07672e+00, 7.93832e-01, -4.29162e+01, 2.7461e+02, -9.74823e+02),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US9110231B2/embodiment-4")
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
