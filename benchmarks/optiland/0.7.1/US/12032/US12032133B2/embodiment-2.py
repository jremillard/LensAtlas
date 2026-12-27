"""US12032133B2/embodiment-2: miniature camera lens, 8 elements, 8.965 mm, f/2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 8.965 / 2
HALF_FIELD = 21.05

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.746, None),  # 1: stop
    (3.266, 1.119, (1.5444, 55.82)),
    (-15.819, 0.085, None),
    (-24.387, 0.27, (1.64, 23.54)),
    (61.878, 0.07, None),  # 5
    (9.181, 0.753, (1.5444, 55.82)),
    (11.302, 0.089, None),
    (12.622, 0.35, (1.661, 20.53)),
    (4.001, 0.691, None),
    (21.573, 0.739, (1.64, 23.54)),  # 10
    (-28.485, 1.018, None),
    (-9.223, 0.504, (1.661, 20.53)),
    (-8.81, 0.21, None),
    (-6.517, 0.5, (1.5444, 55.82)),
    (-6.422, 0.322, None),  # 15
    (-43.922, 0.6, (1.5444, 55.82)),
    (5.574, 0.767, None),
    (INF, 0.21, (1.5168, 64.17)),
    (INF, 0.832, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    2: (-0.55745, -1.2666e-03, -1.3088e-05, 2.2236e-04, -1.4103e-04, 4.5397e-05, -6.6129e-06, 4.5711e-07, -2.5375e-08, 1.9253e-09),
    3: (-184.27, 1.6378e-02, -9.0882e-03, 5.9516e-03, -2.0075e-03, 4.0508e-04, -5.1137e-05, 3.8423e-06, -1.6698e-07, 6.0712e-09),
    4: (-114.53, 2.9806e-02, -1.7232e-02, 1.1691e-02, -4.3094e-03, 9.5982e-04, -1.3225e-04, 9.5738e-06, -2.2054e-07, 2.1419e-10),
    5: (-999.02, 1.1745e-02, 3.0248e-03, 9.3076e-04, -7.6357e-04, 2.1783e-04, -3.2705e-05, 1.4335e-06, -1.5662e-07, 4.195e-08),
    6: (11.643, 4.5974e-04, 1.6307e-02, -7.9455e-03, 2.6587e-03, -5.9364e-04, 8.2681e-05, -5.3704e-06, 3.7222e-07, -9.4596e-08),
    7: (31.373, -6.1471e-03, -6.264e-03, 4.7394e-03, -1.3541e-03, 2.9941e-04, -5.0771e-05, 3.6732e-07, -2.1077e-07, 1.8232e-07),
    8: (-107.52, 5.507e-03, -1.0023e-02, 1.001e-02, -3.4503e-03, 6.1554e-04, -4.9487e-05, -1.4637e-05, 2.2352e-06, 3.2665e-07),
    9: (-5.9059, 1.4367e-02, 2.5958e-03, 4.163e-03, -1.8694e-03, 5.0078e-04, 4.8706e-05, -6.3325e-05, 2.1477e-06, 2.4648e-06),
    10: (103.97, -6.7616e-03, -1.7313e-03, 1.7666e-03, -1.0698e-03, 6.325e-04, -2.0022e-04, 3.4469e-05, -2.4137e-06, -2.6295e-08),
    11: (196.33, -5.2509e-03, -2.1686e-03, -7.4829e-04, 5.7735e-04, -2.0964e-04, 6.1125e-05, -1.062e-05, 6.1464e-07, 4.0868e-08),
    12: (21.384, 2.8085e-04, -3.5631e-03, -2.1242e-04, -1.6037e-03, 1.0023e-03, -3.3558e-04, 5.2809e-05, 9.9395e-07, -5.3375e-07),
    13: (8.2939, -1.5906e-02, 6.0318e-03, -1.8001e-03, -4.9857e-04, 3.7048e-04, -9.3911e-05, 1.3648e-05, -1.8609e-06, 2.4153e-07),
    14: (7.1606, -1.1735e-02, -4.1812e-04, 4.5263e-03, -2.7539e-03, 9.5601e-04, -1.9021e-04, 1.6656e-05, -7.3596e-07, 1.0817e-07),
    15: (-70.832, 8.0561e-03, 4.0506e-03, -4.254e-03, 1.4764e-03, -2.7219e-04, 2.6351e-05, -1.2197e-06, 3.8423e-08, -2.1169e-09),
    16: (141.09, -1.1311e-02, 4.6382e-03, -1.7546e-03, 3.4388e-04, -4.5644e-05, 3.8653e-06, -1.1455e-07, 2.2248e-09, -5.1918e-10),
    17: (-39.162, -2.2644e-02, 4.0232e-03, -8.6815e-04, 1.1822e-04, -1.17e-05, 7.508e-07, -3.1597e-08, 8.3507e-10, 6.025e-11),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US12032133B2/embodiment-2")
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
