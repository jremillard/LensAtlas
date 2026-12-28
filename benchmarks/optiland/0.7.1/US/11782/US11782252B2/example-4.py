"""US11782252B2/example-4: wide-angle lens, 15 elements, 20.485 mm, f/1.44. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 13
EPD = 20.485 / 1.44
HALF_FIELD = 46.565

ROWS = [  # radius, thickness, (index, Abbe number)
    (71.082, 3.67, (1.963, 24.1)),  # 1
    (114.339, 0.25, None),
    (78.465, 2.2, (1.91082, 35.3)),
    (20.152, 11.46, None),
    (-667.984, 2.0, (1.4971, 81.6)),  # 5
    (22.069, 4.48, None),
    (41.136, 5.68, (1.963, 24.1)),
    (-369.876, 9.33, None),
    (-27.196, 1.15, (1.90366, 31.3)),
    (-96.314, 1.6, None),  # 10
    (89.37, 5.12, (2.00069, 25.5)),
    (-60.812, 6.29, None),
    (INF, 0.81, None),  # 13: stop
    (66.463, 8.86, (1.497, 81.5)),
    (-25.422, 1.1, (1.86966, 20)),  # 15
    (86.939, 0.3, None),
    (32.356, 1.3, (2.00272, 19.3)),
    (20.596, 9.45, (1.76802, 49.2)),
    (-195.625, 5.46, None),
    (41.001, 6.36, (1.98612, 16.5)),  # 20
    (-249.338, 2.92, None),
    (57.264, 5.49, (1.497, 81.5)),
    (-84.644, 0.2, None),
    (-115.46, 1.3, (1.74, 28.3)),
    (38.29, 7.14, None),  # 25
    (-57.42, 1.5, (1.9515, 29.8)),
    (160.409, 0.3, None),
    (71.732, 5.79, (1.816, 46.6)),
    (-80.375, 11.3, None),
    (INF, 1.0, (1.51633, 64.1)),  # 30
    (INF, 1.2, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10
    5: (0.0, -7.32632e-07, -9.91938e-09, 4.49119e-11, -7.81269e-14),
    6: (0.0, -2.47848e-05, -3.94834e-08, 7.90588e-11, -2.92105e-13),
    19: (0.0, 7.76814e-06, -1.07177e-09, -2.42865e-12, -4.3454e-15),
    26: (0.0, -3.12808e-05, -3.54254e-08, -2.51064e-10, 0.0),
    27: (0.0, 2.47568e-06, 0.0, 0.0, 0.0),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US11782252B2/example-4")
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
# From surface 29, the last one with power, with the plates as thickness / index.
out["bf"] = paraxial_focus(lens) + (
    sum(t / (glass[0] if glass else 1) for _, t, glass in ROWS[28:-1])
)
out["ih"] = chief_ray_height(lens)
print(json.dumps(out))
