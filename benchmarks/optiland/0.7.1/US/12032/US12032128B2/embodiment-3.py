"""US12032128B2/embodiment-3: miniature camera lens, 8 elements, 7.844 mm, f/2.4. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 7.844 / 2.4
HALF_FIELD = 20.93

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.3, None),  # 1: stop
    (2.796, 0.873, (1.5444, 55.82)),
    (-9.484, 0.05, None),
    (48.525, 0.374, (1.661, 20.53)),
    (-24.87, 0.093, None),  # 5
    (-9.703, 0.385, (1.5444, 55.82)),
    (-10.349, 0.069, None),
    (-3.571, 0.3, (1.64, 23.54)),
    (7.627, 0.14, None),
    (2.265, 0.832, (1.5661, 37.71)),  # 10
    (2.098, 1.411, None),
    (-14.081, 0.703, (1.5444, 55.82)),
    (-3.791, 0.252, None),
    (-3.528, 0.531, (1.661, 20.53)),
    (-2.985, 0.637, None),  # 15
    (35.83, 0.3, (1.5346, 55.69)),
    (3.355, 0.3, None),
    (INF, 0.21, (1.5168, 64.17)),
    (INF, 0.756, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    2: (-0.24354, -6.9132e-04, 3.9359e-04, -4.4197e-04, 3.6036e-04, -3.5477e-04, 2.8204e-04, -1.2948e-04, 3.1494e-05, -3.0419e-06),
    3: (-70.785, 1.7184e-02, -2.858e-02, 3.3496e-02, -2.4305e-02, 1.2262e-02, -4.423e-03, 1.1083e-03, -1.6842e-04, 1.1291e-05),
    4: (-99.0, 2.4011e-02, -4.2581e-02, 3.6391e-02, -1.7028e-02, 3.8935e-03, -4.1434e-04, 1.605e-04, -7.977e-05, 1.1827e-05),
    5: (10.213, 3.7943e-02, -9.0249e-02, 9.3695e-02, -4.7746e-02, 4.2093e-03, 8.9843e-03, -5.2244e-03, 1.2237e-03, -1.0882e-04),
    6: (-98.944, 2.7886e-02, -1.1718e-01, 1.8654e-01, -1.6743e-01, 9.313e-02, -3.1159e-02, 5.6204e-03, -3.7459e-04, -1.1895e-05),
    7: (31.084, -1.2586e-02, -8.0282e-02, 1.8326e-01, -2.0835e-01, 1.5445e-01, -7.6571e-02, 2.4439e-02, -4.5221e-03, 3.6747e-04),
    8: (-12.954, 8.4342e-02, -1.1109e-01, 1.2324e-01, -9.4717e-02, 5.3742e-02, -2.3757e-02, 7.8217e-03, -1.6302e-03, 1.5525e-04),
    9: (30.224, 3.6722e-02, 8.1571e-02, -2.0468e-01, 3.3016e-01, -3.5929e-01, 2.6252e-01, -1.2454e-01, 3.4797e-02, -4.3782e-03),
    10: (-12.461, 2.1691e-02, 2.4575e-02, -5.6949e-02, 1.0382e-01, -1.1561e-01, 8.15e-02, -3.5576e-02, 8.7874e-03, -9.3514e-04),
    11: (-7.4167, 7.9635e-02, -5.3199e-02, 5.5659e-02, -5.4768e-02, 5.0147e-02, -3.7215e-02, 1.9614e-02, -6.2498e-03, 8.9577e-04),
    12: (52.839, 5.0649e-03, -1.1823e-02, 1.3662e-02, -1.1133e-02, 6.1158e-03, -2.2687e-03, 5.5476e-04, -8.0675e-05, 5.2139e-06),
    13: (-1.1, 6.3801e-02, -8.9641e-02, 7.5964e-02, -4.513e-02, 1.8886e-02, -5.5091e-03, 1.0564e-03, -1.1792e-04, 5.7141e-06),
    14: (-24.713, 3.8731e-02, -8.2981e-02, 6.1067e-02, -2.9247e-02, 9.0368e-03, -1.6495e-03, 1.1058e-04, 1.186e-05, -1.6953e-06),
    15: (-1.0313, 6.571e-02, -7.1277e-02, 4.2893e-02, -1.8516e-02, 5.7202e-03, -1.232e-03, 1.7153e-04, -1.3764e-05, 4.9919e-07),
    16: (-89.038, -3.9212e-02, -2.9447e-03, 6.7757e-03, -2.3365e-03, 4.3402e-04, -4.793e-05, 3.0572e-06, -9.8776e-08, 1.0669e-09),
    17: (-16.579, -3.2953e-02, 2.2016e-03, 1.9752e-03, -8.9048e-04, 2.0085e-04, -2.7842e-05, 2.3986e-06, -1.1722e-07, 2.441e-09),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US12032128B2/embodiment-3")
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
