"""US11782252B2/example-6: wide-angle lens, 12 elements, 21.36 mm, f/1.85. Optiland 0.7.1.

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
    (45.625, 2.3, (1.883, 40.8)),  # 1
    (19.973, 9.65, None),
    (97.209, 2.0, (1.58313, 59.4)),
    (21.326, 7.63, None),
    (36.738, 5.31, (2.00069, 25.5)),  # 5
    (480.286, 9.06, None),
    (-30.454, 1.15, (1.5927, 35.3)),
    (69.634, 1.8, None),
    (47.02, 4.26, (2.001, 29.1)),
    (-71.406, 2.84, None),  # 10
    (INF, 2.28, None),  # 11: stop
    (37.424, 6.7, (1.497, 81.5)),
    (-22.021, 1.2, (2.00272, 19.3)),
    (233.42, 4.87, None),
    (26.449, 5.54, (1.497, 81.5)),  # 15
    (-61.434, 3.13, None),
    (33.156, 3.83, (1.95906, 17.5)),
    (352.565, 4.89, None),
    (-62.492, 1.1, (1.86966, 20)),
    (74.819, 2.81, None),  # 20
    (-64.366, 1.6, (1.88202, 37.2)),
    (-348.609, 3.47, None),
    (57.982, 3.37, (1.883, 40.8)),
    (209.001, 12.02, None),
    (INF, 1.0, (1.51633, 64.1)),  # 25
    (INF, 1.2, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (0.0, 3.39713e-06, -6.1893e-08, 1.64082e-10, -2.13584e-13),
    4: (0.0, -1.35737e-05, -1.22108e-07, 2.45038e-10, -4.58318e-13),
    21: (0.0, -1.81608e-05, -1.52507e-07, -1.75893e-10, 0.0),
    22: (0.0, 3.57569e-05, -6.07934e-08, 0.0, 0.0),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US11782252B2/example-6")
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
