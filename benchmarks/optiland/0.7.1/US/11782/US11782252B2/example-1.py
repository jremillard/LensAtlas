"""US11782252B2/example-1: wide-angle lens, 14 elements, 18.54 mm, f/1.85. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 13
EPD = 18.54 / 1.85
HALF_FIELD = 49.409

ROWS = [  # radius, thickness, (index, Abbe number)
    (87.534, 3.63, (2.001, 29.1)),  # 1
    (174.045, 0.25, None),
    (85.847, 2.3, (1.883, 40.8)),
    (17.994, 8.44, None),
    (79.201, 2.0, (1.58313, 59.4)),  # 5
    (18.631, 6.73, None),
    (38.819, 4.59, (1.963, 24.1)),
    (-399.688, 6.69, None),
    (-29.653, 1.15, (1.5927, 35.3)),
    (104.068, 1.8, None),  # 10
    (54.406, 3.5, (2.001, 29.1)),
    (-72.063, 4.7, None),
    (INF, 5.34, None),  # 13: stop
    (56.675, 6.43, (1.497, 81.5)),
    (-17.7, 0.8, (2.00272, 19.3)),  # 15
    (191.339, 0.3, None),
    (28.557, 1.0, (1.963, 24.1)),
    (17.548, 7.23, (1.713, 53.9)),
    (-60.601, 2.89, None),
    (37.284, 4.55, (1.98612, 16.5)),  # 20
    (-98.995, 5.32, None),
    (-72.09, 1.3, (1.69895, 30.1)),
    (79.649, 3.8, None),
    (-77.183, 1.7, (1.88202, 37.2)),
    (86.812, 0.15, None),  # 25
    (36.34, 7.0, (1.497, 81.5)),
    (-138.658, 12.23, None),
    (INF, 1.0, (1.51633, 64.1)),
    (INF, 1.2, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10
    5: (0.0, 4.85327e-06, -8.52073e-08, 2.83672e-10, -4.82069e-13),
    6: (0.0, -2.49473e-05, -1.68237e-07, 3.81613e-10, -1.10838e-12),
    24: (0.0, -4.59053e-05, -5.93749e-08, -4.47509e-10, 0.0),
    25: (0.0, 1.28334e-05, 3.65924e-08, -1.48455e-10, 0.0),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US11782252B2/example-1")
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
# From surface 27, the last one with power, with the plates as thickness / index.
out["bf"] = paraxial_focus(lens) + (
    sum(t / (glass[0] if glass else 1) for _, t, glass in ROWS[26:-1])
)
out["ih"] = chief_ray_height(lens)
print(json.dumps(out))
