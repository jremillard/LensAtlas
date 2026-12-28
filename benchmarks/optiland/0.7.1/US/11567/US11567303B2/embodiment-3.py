"""US11567303B2/embodiment-3: miniature camera lens, 5 elements, 5.251 mm, f/2.42. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 5.251 / 2.42
HALF_FIELD = 18.42

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.262, None),  # 1: stop
    (1.883, 0.887, (1.5346, 55.69)),
    (-35.059, 0.131, None),
    (48.002, 0.272, (1.661, 20.53)),
    (3.293, 1.195, None),  # 5
    (4.75, 0.799, (1.661, 20.53)),
    (13.387, 0.471, None),
    (12.872, 0.811, (1.6153, 25.94)),
    (2.559, 0.517, None),
    (3.828, 0.328, (1.661, 20.53)),  # 10
    (7.712, 0.1, None),
    (INF, 0.21, (1.5168, 64.17)),
    (INF, 0.322, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (0.12326, -6.9918e-04, 8.5374e-03, -2.7958e-02, 4.9389e-02, -4.7576e-02, 2.3286e-02, -4.5911e-03),
    3: (200.0, 3.512e-02, -2.7142e-02, 2.4843e-02, -2.8236e-02, 2.2847e-02, -9.4356e-03, 1.5175e-03),
    4: (-200.0, 2.4428e-02, -3.3e-02, 5.6803e-02, -8.1831e-02, 8.1203e-02, -4.0101e-02, 7.4197e-03),
    5: (6.5076, -5.8985e-03, -1.6645e-02, 6.0309e-02, -1.0795e-01, 1.1871e-01, -6.1671e-02, 1.0734e-02),
    6: (-7.8315, -2.8044e-03, 2.2675e-02, -4.8826e-02, 6.1616e-02, -4.3697e-02, 1.8212e-02, -3.203e-03),
    7: (-265.41, -3.8023e-02, 6.6788e-02, -9.4816e-02, 7.0407e-02, -2.361e-02, 1.6268e-03, 1.2771e-03),
    8: (23.268, -1.7208e-01, 1.5253e-01, -1.1175e-01, 2.3769e-02, 1.4866e-02, -7.3179e-03, 8.9391e-04),
    9: (-6.9243, -1.5058e-01, 1.187e-01, -4.1372e-02, -8.3486e-03, 1.0537e-02, -2.7164e-03, 2.2868e-04),
    10: (-53.372, 1.5905e-01, -5.2199e-01, 3.9941e-01, -8.7072e-02, -4.3698e-02, 2.5068e-02, -3.4282e-03),
    11: (15.07, 2.6267e-01, -6.4135e-01, 5.782e-01, -2.8613e-01, 7.9937e-02, -1.1857e-02, 7.2649e-04),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US11567303B2/embodiment-3")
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
