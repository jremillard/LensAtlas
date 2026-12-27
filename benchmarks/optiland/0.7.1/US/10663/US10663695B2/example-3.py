"""US10663695B2/example-3: miniature camera lens, 6 elements, 3.91 mm, f/1.7. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 3.91 / 1.7
HALF_FIELD = 39.0

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.4148, None),  # 1: stop
    (1.6175, 0.7137, (1.544, 55.86)),
    (5.7426, 0.0252, None),
    (5.1349, 0.21, (1.661, 20.37)),
    (4.2356, 0.5015, None),  # 5
    (-14.9483, 0.4384, (1.661, 20.37)),
    (72.0036, 0.0504, None),
    (-4.7552, 0.9477, (1.535, 55.66)),
    (-1.4215, 0.02, None),
    (4.77, 0.3658, (1.614, 25.58)),  # 10
    (2.64, 0.2782, None),
    (3.0573, 0.3993, (1.535, 55.66)),
    (1.2552, 0.4, None),
    (INF, 0.21, (1.517, 64.2)),
    (INF, 0.4232, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (0.0, 1.67583e-02, -9.131112e-02, 2.972311e-01, -5.459363e-01, 5.51933e-01, -2.927886e-01, 6.020633e-02),
    3: (0.0, -3.075204e-01, 6.868693e-01, -1.091956e+00, 1.23289e+00, -9.653794e-01, 4.459986e-01, -8.829163e-02),
    4: (0.0, -3.110407e-01, 7.592557e-01, -1.266736e+00, 1.639565e+00, -1.480384e+00, 7.938588e-01, -1.784782e-01),
    5: (0.0, -4.184615e-02, 1.000237e-01, -7.685139e-02, 1.504258e-01, -3.44605e-01, 3.763308e-01, -1.507638e-01),
    6: (0.0, -1.74496e-01, 4.125112e-01, -2.028268e+00, 5.004237e+00, -7.110474e+00, 5.324747e+00, -1.640728e+00),
    7: (0.0, -1.955987e-01, 3.715015e-01, -5.593222e-01, 4.026639e-01, -1.033344e-01, -2.033619e-02, 1.290651e-02),
    8: (0.0, -1.637552e-01, 5.865762e-01, -9.429588e-01, 8.842064e-01, -4.704424e-01, 1.31037e-01, -1.497701e-02),
    9: (-5.119861, -7.038125e-02, -4.426055e-02, 9.965855e-02, -6.154976e-02, 2.456451e-02, -6.155751e-03, 6.450635e-04),
    10: (-1.0, 9.5466e-02, -3.013795e-01, 2.517653e-01, -1.18544e-01, 2.731154e-02, -1.963429e-03, -1.128505e-04),
    11: (-1.0, 5.588236e-03, -1.675713e-01, 1.360497e-01, -6.134956e-02, 1.631496e-02, -2.343932e-03, 1.393502e-04),
    12: (0.0, -4.164567e-01, 2.42215e-01, -7.382361e-02, 1.338864e-02, -1.462763e-03, 8.938939e-05, -2.368584e-06),
    13: (-6.492679, -1.97702e-01, 1.105875e-01, -3.312239e-02, 5.821833e-03, -6.040631e-04, 3.465772e-05, -8.599661e-07),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US10663695B2/example-3")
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
