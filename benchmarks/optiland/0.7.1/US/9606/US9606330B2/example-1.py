"""US9606330B2/example-1: camera lens, 7 elements, 29.19 mm, f/2.88. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 4
EPD = 29.19 / 2.88
HALF_FIELD = 25.9

ROWS = [  # radius, thickness, (index, Abbe number)
    (48.297, 0.8, (1.5927, 35.3)),  # 1
    (7.557, 3.04, (1.91082, 35.3)),
    (122.738, 1.22, None),
    (INF, 1.8, None),  # 4: stop
    (-15.443, 0.7, (1.5927, 35.3)),  # 5
    (6.416, 5.06, (1.62041, 60.3)),
    (-9.746, 0.6, None),
    (-7.554, 2.8, (1.58313, 59.5)),
    (-22.919, 4.5, None),
    (-12.915, 1.7, (1.84666, 23.8)),  # 10
    (-21.162, 0.2, None),
    (-202.774, 4.3, (1.90366, 31.3)),
    (-22.487, 6.0, None),
    (INF, 2.8, (1.5168, 64.2)),
    (INF, 5.173894, None),  # 15
]

ASPHERES = {  # surface: K, A3, A4, ... A20
    8: (-1.0, 6.9622149e-03, -1.7251603e-02, 2.2394554e-02, -1.5275629e-02, 3.1350624e-03, 2.6653676e-03, -1.9393093e-03, 2.5998419e-04, 1.7720892e-04, -6.8579204e-05, -9.9188983e-07, 4.5920468e-06, -6.0414099e-07, -1.0345902e-07, 2.8011243e-08, -2.2694472e-10, -4.0009448e-10, 2.8985323e-11),
    9: (-1.0, 6.2340893e-03, -1.074383e-02, 9.6956861e-03, -3.9915108e-03, -1.2002494e-04, 8.1445534e-04, -2.8017286e-04, -3.9636624e-06, 2.3185531e-05, -4.0771733e-06, -5.2082735e-07, 2.3298727e-07, -1.1418578e-08, -4.3437939e-09, 5.8129007e-10, 1.3062657e-11, -6.2155182e-12, 3.0227519e-13),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US9606330B2/example-1")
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
# From surface 13, the last one with power, with the plates as thickness / index.
out["bf"] = paraxial_focus(lens) + (
    sum(t / (glass[0] if glass else 1) for _, t, glass in ROWS[12:-1])
)
out["ih"] = chief_ray_height(lens)
print(json.dumps(out))
