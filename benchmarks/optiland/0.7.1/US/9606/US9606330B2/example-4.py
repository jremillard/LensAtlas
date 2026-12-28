"""US9606330B2/example-4: camera lens, 7 elements, 27.13 mm, f/2.88. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 4
EPD = 27.13 / 2.88
HALF_FIELD = 27.6

ROWS = [  # radius, thickness, (index, Abbe number)
    (28.154, 0.8, (1.5927, 35.3)),  # 1
    (6.844, 3.04, (1.883, 40.8)),
    (44.745, 1.78, None),
    (INF, 2.2, None),  # 4: stop
    (-11.727, 0.7, (1.7552, 27.5)),  # 5
    (29.071, 2.67, (1.83481, 42.7)),
    (-9.058, 0.6, None),
    (-6.804, 1.99, (1.58313, 59.5)),
    (-18.112, 4.5, None),
    (-16.735, 1.7, (1.84666, 23.8)),  # 10
    (-30.255, 0.2, None),
    (147.601, 4.28, (1.883, 40.8)),
    (-27.296, 6.0, None),
    (INF, 2.8, (1.5168, 64.2)),
    (INF, 4.456939, None),  # 15
]

ASPHERES = {  # surface: K, A3, A4, ... A20
    8: (-1.0, 7.5466615e-03, -1.7307527e-02, 2.2393226e-02, -1.5275929e-02, 3.1350341e-03, 2.6653658e-03, -1.9393094e-03, 2.5998419e-04, 1.7720892e-04, -6.8579204e-05, -9.9188983e-07, 4.5920468e-06, -6.0414099e-07, -1.0345902e-07, 2.8011243e-08, -2.2694472e-10, -4.0009448e-10, 2.8985323e-11),
    9: (-1.0, 6.7053702e-03, -1.0708295e-02, 9.6939563e-03, -3.9915902e-03, -1.2002676e-04, 8.1445525e-04, -2.8017287e-04, -3.9636633e-06, 2.3185531e-05, -4.0771733e-06, -5.2082735e-07, 2.3298727e-07, -1.1418578e-08, -4.3437939e-09, 5.8129007e-10, 1.3062657e-11, -6.2155182e-12, 3.0227519e-13),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US9606330B2/example-4")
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
