"""US12032130B2/embodiment-3: wide-angle lens, 6 elements, 2.98 mm, f/2.4. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 2.98 / 2.4
HALF_FIELD = 62.6

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -2.047, None),  # 1: stop
    (-15.915, 0.574, (1.5444, 55.82)),
    (8.177, 1.002, None),
    (2.875, 0.3, (1.5444, 55.82)),
    (5.606, 0.227, None),  # 5
    (-240.528, 0.878, (1.5444, 55.82)),
    (-1.299, 0.02, None),
    (7.05, 0.259, (1.67, 19.39)),
    (2.342, 0.787, None),
    (-1.933, 0.835, (1.5444, 55.82)),  # 10
    (-1.502, 0.158, None),
    (2.835, 1.204, (1.67, 19.39)),
    (1.448, 0.607, None),
    (INF, 0.21, (1.5168, 64.21)),
    (INF, 0.269, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    2: (11.826, 6.6101e-02, -2.3738e-02, 9.3341e-03, -2.9033e-03, 6.2541e-04, -8.061e-05, 3.9579e-06, 2.5223e-07, -2.8018e-08),
    3: (13.475, 7.9586e-02, 1.6261e-02, -8.3728e-02, 1.2432e-01, -1.0682e-01, 5.719e-02, -1.8757e-02, 3.4229e-03, -2.6394e-04),
    4: (-1.482, -3.8006e-03, -1.4735e-01, 5.5257e-01, -1.7356e+00, 3.1746e+00, -3.522e+00, 2.38e+00, -8.9234e-01, 1.4059e-01),
    5: (-54.293, 2.0016e-02, -7.5857e-02, 1.3373e-01, -1.097e+00, 3.927e+00, -7.2881e+00, 7.6505e+00, -4.2381e+00, 9.5052e-01),
    6: (-80.0, -3.2541e-02, -1.962e-01, 1.0907e+00, -5.265e+00, 1.4592e+01, -2.5437e+01, 2.8374e+01, -2.025e+01, 7.4141e+00),
    7: (-1.7654, 7.9126e-02, -6.3558e-01, 1.9064e+00, -5.0379e+00, 9.7e+00, -1.2644e+01, 1.0347e+01, -4.7777e+00, 9.4308e-01),
    8: (-33.448, -8.2221e-02, -4.8146e-02, 7.2798e-02, -1.0136e-01, 7.6028e-02, 2.2455e-03, -5.4346e-02, 3.7953e-02, -8.2394e-03),
    9: (-27.114, 9.5585e-03, -6.3569e-02, 4.7596e-02, -2.5461e-02, 1.6856e-02, -1.2686e-02, 6.4609e-03, -1.6756e-03, 1.6649e-04),
    10: (-2.5728, -3.5723e-02, -1.231e-01, 2.081e-01, -1.4791e-01, 3.4592e-02, 2.0212e-02, -1.5737e-02, 3.9121e-03, -3.4592e-04),
    11: (-0.96578, -2.7347e-01, 5.1694e-01, -7.2793e-01, 7.0052e-01, -4.4065e-01, 1.7606e-01, -4.2486e-02, 5.6036e-03, -3.0877e-04),
    12: (-55.704, -8.5157e-02, 4.5628e-02, -8.9504e-03, -3.1805e-03, 2.2606e-03, -5.7717e-04, 7.7989e-05, -5.554e-06, 1.6475e-07),
    13: (-5.1789, -4.9029e-02, 1.861e-02, -4.3592e-03, 6.3548e-04, -5.9345e-05, 3.5288e-06, -1.2883e-07, 2.6208e-09, -2.2646e-11),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US12032130B2/embodiment-3")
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
