"""US12455434B2/example-10: miniature camera lens, 8 elements, 7.517 mm, f/2.21. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 7.517 / 2.21
HALF_FIELD = 37.7

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.411, None),  # 1: stop
    (2.596, 0.674, (1.544, 56.44)),
    (8.138, 0.029, None),
    (3.814, 0.208, (1.671, 19.24)),
    (2.85, 0.231, None),  # 5
    (6.565, 0.674, (1.544, 56.44)),
    (22.636, 0.665, None),
    (-11.425, 0.297, (1.544, 56.44)),
    (-12.891, 0.914, None),
    (-4.518, 0.308, (1.671, 19.24)),  # 10
    (-4.982, 0.059, None),
    (-13.974, 0.539, (1.535, 55.69)),
    (-761.323, 0.157, None),
    (6.682, 0.469, (1.535, 55.69)),
    (5.757, 0.136, None),  # 15
    (2.45, 0.748, (1.535, 55.69)),
    (2.03, 0.4, None),
    (INF, 0.21, (1.517, 64.2)),
    (INF, 1.357, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    2: (-0.7800788, 2.259756e-03, 4.85921e-03, -9.714802e-05, -6.513686e-03, 8.256606e-03, -4.948526e-03, 1.612779e-03, -2.745124e-04, 1.870537e-05),
    3: (0.0, -2.263685e-02, 4.625199e-02, -3.556105e-02, 8.867962e-03, 8.248098e-03, -8.521161e-03, 3.50233e-03, -7.270678e-04, 6.179637e-05),
    4: (-1.134256, -4.570544e-02, 5.229753e-02, -4.233803e-02, 1.40618e-02, 6.570036e-03, -8.385051e-03, 3.498186e-03, -7.031838e-04, 5.678058e-05),
    5: (-3.302852, -5.685774e-03, 1.611965e-02, -3.352994e-02, 5.845593e-02, -6.360897e-02, 4.274939e-02, -1.699089e-02, 3.632925e-03, -3.21659e-04),
    6: (0.0, 2.137209e-02, -1.648016e-02, 3.059067e-02, -2.189355e-02, 3.292229e-03, 6.579173e-03, -4.79761e-03, 1.312491e-03, -1.303663e-04),
    7: (0.0, -5.338864e-03, 2.807761e-02, -5.750241e-02, 7.224604e-02, -5.137687e-02, 1.909982e-02, -2.155563e-03, -6.645505e-04, 1.654653e-04),
    8: (0.0, -4.620531e-02, 2.818861e-03, -1.165516e-02, 1.429689e-02, -9.40884e-03, 1.201335e-03, 2.129113e-03, -1.165998e-03, 1.841889e-04),
    9: (0.0, -4.333603e-02, 1.079328e-02, -8.425565e-03, -6.693529e-03, 1.906165e-02, -1.664916e-02, 7.494122e-03, -1.747217e-03, 1.674656e-04),
    10: (0.0, -7.382797e-02, 4.278367e-02, -1.867729e-02, -1.116712e-03, 6.981011e-03, -4.007819e-03, 1.007819e-03, -1.028962e-04, 1.157849e-06),
    11: (0.0, -7.078231e-02, 4.848025e-02, -2.652695e-02, 4.900903e-03, 3.375711e-03, -2.487501e-03, 6.955266e-04, -9.298546e-05, 4.9329e-06),
    12: (0.0, 3.063638e-02, -6.363666e-04, -1.327707e-02, 8.014763e-03, -2.661611e-03, 5.704656e-04, -8.133317e-05, 6.862196e-06, -2.434321e-07),
    13: (0.0, -1.950597e-03, 1.615116e-02, -9.9806e-03, 2.421006e-03, -2.289203e-04, -1.647562e-05, 6.105786e-06, -5.527009e-07, 1.768444e-08),
    14: (-0.231495, -2.546252e-02, 1.005901e-02, -6.60716e-03, 2.217415e-03, -4.58588e-04, 5.898908e-05, -4.487298e-06, 1.837032e-07, -3.125032e-09),
    15: (0.0, -2.977599e-03, -2.116494e-03, -1.539776e-03, 7.344064e-04, -1.543799e-04, 1.813676e-05, -1.208832e-06, 4.267634e-08, -6.194602e-10),
    16: (-1.18646, -1.025518e-01, 3.080537e-02, -7.603131e-03, 1.256611e-03, -1.310196e-04, 8.550576e-06, -3.39853e-07, 7.54617e-09, -7.203284e-11),
    17: (-4.662067, -5.165063e-02, 1.290557e-02, -2.664945e-03, 3.707512e-04, -3.272888e-05, 1.818394e-06, -6.210383e-08, 1.195999e-09, -9.907364e-12),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US12455434B2/example-10")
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
