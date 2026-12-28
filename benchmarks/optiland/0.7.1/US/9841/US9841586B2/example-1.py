"""US9841586B2/example-1: camera lens, 7 elements, 25.875 mm, f/1.76. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 5
EPD = 25.875 / 1.76
HALF_FIELD = 22.6837

ROWS = [  # radius, thickness, (index, Abbe number)
    (21.8257, 5.317, (1.90366, 31.3)),  # 1
    (66.5137, 2.0578, None),
    (96.7428, 2.0, (1.52996, 55.8)),
    (9.1284, 11.4976, None),
    (INF, 3.5147, None),  # 5: stop
    (-25.3844, 1.2, (1.6355, 23.9)),
    (83.3449, 0.7252, None),
    (55.2884, 4.8843, (1.72916, 54.7)),
    (-17.1009, 0.15, None),
    (35.67, 5.9863, (1.52996, 55.8)),  # 10
    (-22.1954, 1.9, None),
    (-149.8045, 2.0, (1.6355, 23.9)),
    (12.6184, 9.059, None),
    (48.7106, 6.0779, (1.84666, 23.8)),
    (-35.3499, 11.43, None),  # 15
    (INF, 4.2, (1.5168, 64.2)),
    (INF, 1.000149, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    3: (0.0, 1.95207e-05, -9.8121e-08, 2.7145e-10, 0.0, 0.0),
    4: (0.0, 1.69672e-06, 9.39629e-08, -5.08386e-09, 0.0, 0.0),
    6: (0.0, -1.15216e-04, 5.29641e-08, -2.99237e-10, 0.0, 0.0),
    10: (0.0, 1.38272e-05, -9.10686e-08, 1.0282e-09, -5.48203e-12, 0.0),
    11: (0.0, 1.7202e-05, 1.5135e-07, 0.0, 0.0, 0.0),
    12: (0.00000000000000228019, 6.80547e-06, -5.02168e-07, 4.09336e-09, -1.25341e-11, 2.28019e-15),
    13: (-0.636846, 2.38781e-05, -8.31023e-07, 6.38516e-09, -2.15468e-11, 0.0),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US9841586B2/example-1")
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
