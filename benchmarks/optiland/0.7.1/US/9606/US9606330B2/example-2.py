"""US9606330B2/example-2: seven-element camera lens with odd aspheres. Optiland 0.7.1."""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
D = 0.5876
FOCAL = 24.83
F_NUMBER = 2.88
HALF_FIELD = 30.5

ASPHERES = {  # K, A3 to A20
    8: (
        -1, 7.1460242e-03, -1.743534e-02, 2.2383922e-02, -1.5276262e-02, 3.1350278e-03,
        2.6653659e-03, -1.9393094e-03, 2.5998419e-04, 1.7720892e-04, -6.8579204e-05,
        -9.9188983e-07, 4.5920468e-06, -6.0414099e-07, -1.0345902e-07, 2.8011243e-08,
        -2.2694472e-10, -4.0009448e-10, 2.8985323e-11,
    ),
    9: (
        -1, 6.5385047e-03, -1.0741587e-02, 9.7005171e-03, -3.9909393e-03, -1.1998465e-04,
        8.1445762e-04, -2.8017274e-04, -3.9636571e-06, 2.3185531e-05, -4.0771733e-06,
        -5.2082735e-07, 2.3298727e-07, -1.1418578e-08, -4.3437939e-09, 5.8129007e-10,
        1.3062657e-11, -6.2155182e-12, 3.0227519e-13,
    ),
}  # fmt: skip

ROWS = [  # radius, thickness, (index, Abbe number)
    (96.878, 0.8, (1.48749, 70.2)),
    (6.359, 3.04, (1.755, 52.3)),
    (-349.32, 0.67, None),
    (INF, 1.8, None),
    (-10.527, 0.7, (1.62588, 35.7)),
    (7.2, 4.08, (1.72916, 54.7)),
    (-8.208, 0.6, None),
    (-6.244, 2.35, (1.58313, 59.5)),
    (-20.424, 4.5, None),
    (-45.305, 1.36, (1.84666, 23.8)),
    (97.196, 0.2, None),
    (44.184, 4.3, (1.90366, 31.3)),
    (-39.435, 6, None),
    (INF, 2.8, (1.5168, 64.2)),
    (INF, 3.376693, None),
]


def value(x):
    return float(np.ravel(x)[0])


def build(rows):
    lens = Optic("US9606330B2/example-2")
    lens.surfaces.add(index=0, thickness=INF)
    for i, (radius, thickness, glass) in enumerate(rows, start=1):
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
            is_stop=i == 4,
            **extra,
        )
    lens.surfaces.add(index=len(rows) + 1)
    lens.set_aperture("EPD", FOCAL / F_NUMBER)
    lens.fields.set_type("angle")
    lens.fields.add(y=0)
    lens.fields.add(y=HALF_FIELD)
    lens.wavelengths.add(D, is_primary=True)
    return lens


lens = build(ROWS)
out = {"f": value(lens.paraxial.f2())}
# Back focus in air: the lens cut after surface 13, the last one with power.
y, u = build(ROWS[:13]).paraxial.marginal_ray()
out["bf"] = -value(y[-2]) / value(u[-2])
lens.ray_tracer.set_aiming("robust")
out["ih"] = abs(value(lens.trace_generic(0, 1, 0, 0, D).y))
print(json.dumps(out))
