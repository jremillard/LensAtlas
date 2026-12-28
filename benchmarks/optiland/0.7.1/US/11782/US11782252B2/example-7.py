"""US11782252B2/example-7: wide-angle lens, 12 elements, 21.36 mm, f/1.85. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 11
EPD = 21.36 / 1.85
HALF_FIELD = 45.368

ROWS = [  # radius, thickness, (index, Abbe number)
    (54.177, 2.3, (1.816, 46.6)),  # 1
    (20.044, 9.3, None),
    (87.014, 2.0, (1.58313, 59.4)),
    (21.341, 7.51, None),
    (34.914, 5.76, (2.0033, 28.3)),  # 5
    (471.293, 9.2, None),
    (-35.278, 1.15, (1.5927, 35.3)),
    (51.765, 1.8, None),
    (43.869, 4.14, (2.001, 29.1)),
    (-88.899, 3.11, None),  # 10
    (INF, 3.2, None),  # 11: stop
    (36.625, 7.77, (1.497, 81.5)),
    (-20.631, 1.2, (2.00272, 19.3)),
    (178.185, 2.95, None),
    (28.865, 5.1, (1.55032, 75.5)),  # 15
    (-55.41, 3.5, None),
    (36.0, 3.79, (1.95906, 17.5)),
    (1773.017, 5.03, None),
    (-59.537, 1.1, (1.72825, 28.5)),
    (63.303, 2.93, None),  # 20
    (-91.851, 1.6, (1.88202, 37.2)),
    (-31321.373, 2.97, None),
    (57.189, 3.44, (1.883, 40.8)),
    (218.987, 11.96, None),
    (INF, 1.0, (1.51633, 64.1)),  # 25
    (INF, 1.2, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (0.0, 5.14973e-06, -5.89074e-08, 1.49456e-10, -1.92361e-13),
    4: (0.0, -1.05846e-05, -1.12184e-07, 2.13747e-10, -4.23379e-13),
    21: (0.0, -3.12505e-05, -1.05043e-07, -3.7054e-10, 0.0),
    22: (0.0, 2.03266e-05, -2.97689e-08, 0.0, 0.0),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US11782252B2/example-7")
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
# From surface 24, the last one with power, with the plates as thickness / index.
out["bf"] = paraxial_focus(lens) + (
    sum(t / (glass[0] if glass else 1) for _, t, glass in ROWS[23:-1])
)
out["ih"] = chief_ray_height(lens)
print(json.dumps(out))
