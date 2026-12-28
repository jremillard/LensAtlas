"""US11402613B2/embodiment-3: miniature camera lens, 6 elements, 3.484 mm, f/2.8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 3.484 / 2.8
HALF_FIELD = 42.545

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.1, None),  # 1: stop
    (1.428, 0.457, (1.5439, 55.95)),
    (3.194, 0.131, None),
    (4.583, 0.434, (1.5439, 55.95)),
    (-12.831, 0.264, None),  # 5
    (-2.392, 0.304, (1.5672, 37.49)),
    (-1.049, 0.06, None),
    (-1.475, 0.285, (1.6713, 19.24)),
    (4.332, 0.137, None),
    (4.213, 0.763, (1.6713, 19.24)),  # 10
    (-3.116, 0.177, None),
    (11.866, 0.56, (1.5843, 28.25)),
    (1.352, 0.3, None),
    (INF, 0.21, (1.5168, 64.17)),
    (INF, 0.269, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    2: (0.67922, -7.2087e-02, 1.6643e-01, -1.1989e+00, 1.8699e+00, -3.695e-01, 4.7949e-01, -2.3443e+00, 0.0, 0.0),
    3: (0.0, -8.8375e-02, 2.7805e-02, -1.4639e+00, 2.4355e+00, 6.3939e-02, 9.3496e-01, 5.4409e-04, 0.0, 0.0),
    4: (0.0, -8.5932e-02, 1.5858e-01, -1.9059e+00, 2.5934e+00, 1.1957e+00, -4.3393e-01, 1.2455e-03, 0.0, 0.0),
    5: (0.0, -6.7032e-02, -2.3614e-01, 4.8057e-01, -1.1549e+00, -5.7352e-01, 2.2172e-01, 2.8469e+00, 0.0, 0.0),
    6: (3.8175, -2.3809e-01, 1.9427e-01, -2.1922e-01, 1.3533e-01, -6.2366e-01, -1.2484e+00, -7.9698e-01, 0.0, 0.0),
    7: (-5.3281, -1.5952e-01, 5.7729e-03, 3.9128e-02, 5.552e-02, -2.0581e-01, -1.636e-01, 2.0901e-01, 0.0, 0.0),
    8: (-13.165, -1.2486e-01, 1.2179e-01, -8.1238e-01, 1.4009e+00, -2.0147e+00, 1.763e+00, -5.7811e-01, 0.0, 0.0),
    9: (0.0, -1.7245e-01, 4.7638e-02, -9.4734e-02, 9.6978e-02, -1.0513e-01, 6.5267e-02, -1.1686e-02, 0.0, 0.0),
    10: (0.0, -1.3988e-02, -1.7284e-01, 2.1818e-01, -1.8195e-01, 7.7709e-02, -1.8375e-02, 2.4158e-03, 0.0, 0.0),
    11: (-5.5793, 1.8659e-01, -3.6096e-01, 3.2458e-01, -1.5799e-01, 4.2509e-02, -5.9072e-03, 3.275e-04, 0.0, 0.0),
    12: (14.621, -9.4422e-02, -2.8807e-01, 3.6663e-01, -1.8672e-01, 4.5892e-02, -3.5118e-03, -7.6102e-04, 1.8221e-04, -1.1205e-05),
    13: (-2.9472, -1.9688e-01, 7.421e-02, 8.9248e-03, -2.4421e-02, 1.2587e-02, -3.4766e-03, 5.5671e-04, -4.8508e-05, 1.7778e-06),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US11402613B2/embodiment-3")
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


def chief_ray_height(lens):
    try:
        return abs(value(lens.trace_generic(0, 1, 0, 0, WAVELENGTH).y))
    except ValueError:  # no chief ray found
        return np.nan


out = {"f": value(lens.paraxial.f2())}
out["ih"] = chief_ray_height(lens)
print(json.dumps(out))
