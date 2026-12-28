"""US12050307B2/example-1: wide-angle lens, 7 elements, 6.86 mm, f/1.94. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 6.86 / 1.94
HALF_FIELD = 48.9

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.4488, None),  # 1: stop
    (2.9433, 0.7057, (1.535, 55.69)),
    (7.0325, 0.5027, None),
    (27.222, 0.7397, (1.535, 55.69)),
    (-5.9734, 0.05, None),  # 5
    (-10.7551, 0.36, (1.671, 19.24)),
    (-117.0592, 0.7581, None),
    (-7.2279, 0.6516, (1.671, 19.24)),
    (-6.4085, 0.4531, None),
    (46.6888, 0.6984, (1.535, 55.69)),  # 10
    (-33.5622, 0.2967, None),
    (14.4177, 0.7448, (1.588, 28.36)),
    (8.8989, 0.2902, None),
    (15.3198, 0.795, (1.567, 37.4)),
    (3.0719, 0.4732, None),  # 15
    (INF, 0.15, (1.517, 64.2)),
    (INF, 0.6312, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    2: (-1.19905, 1.707008e-04, 6.217007e-03, -1.239083e-02, 1.268628e-02, -8.5329e-03, 3.683173e-03, -1.002861e-03, 1.57285e-04, -1.079224e-05),
    3: (-1.428479, -4.708596e-03, 3.295552e-03, -1.403652e-02, 1.984553e-02, -1.667355e-02, 8.519971e-03, -2.612645e-03, 4.460333e-04, -3.270033e-05),
    4: (0.0, -7.740247e-03, -3.497123e-03, 5.30274e-03, -5.861894e-03, 3.734918e-03, -1.367725e-03, 2.723448e-04, -2.136621e-05, -6.014698e-07),
    5: (0.0, -2.029489e-02, 1.043519e-02, -2.266921e-02, 2.57884e-02, -1.679502e-02, 6.626039e-03, -1.576054e-03, 2.09228e-04, -1.205124e-05),
    6: (0.0, -1.432747e-02, 1.377444e-02, -3.335675e-02, 3.840333e-02, -2.553448e-02, 1.053957e-02, -2.664629e-03, 3.828001e-04, -2.408381e-05),
    7: (0.0, 1.691648e-03, -7.99364e-03, 1.162596e-02, -1.632349e-02, 1.422063e-02, -7.460568e-03, 2.33569e-03, -4.021808e-04, 2.957023e-05),
    8: (0.0, -1.183651e-03, -7.908446e-03, 1.185228e-02, -1.365429e-02, 9.318277e-03, -4.021177e-03, 1.054711e-03, -1.538271e-04, 9.566519e-06),
    9: (0.0, 6.762549e-03, -1.138976e-02, 8.134995e-03, -4.436942e-03, 1.638393e-03, -4.01387e-04, 6.096954e-05, -5.075593e-06, 1.746726e-07),
    10: (0.0, 3.785304e-02, -2.463785e-02, 9.505884e-03, -3.271713e-03, 8.329772e-04, -1.40756e-04, 1.440551e-05, -7.932841e-07, 1.79051e-08),
    11: (0.0, 6.223526e-02, -2.421619e-02, 5.382534e-03, -8.194921e-04, 8.592193e-05, -6.100241e-06, 2.800015e-07, -7.491335e-09, 8.87113e-11),
    12: (0.0, 2.298245e-02, -1.322268e-02, 2.625371e-03, -2.941353e-04, 2.064023e-05, -9.287629e-07, 2.613086e-08, -4.192484e-10, 2.927727e-12),
    13: (0.0, 1.355095e-02, -7.489018e-03, 1.349898e-03, -1.37312e-04, 8.728717e-06, -3.548209e-07, 8.962083e-09, -1.277644e-10, 7.828178e-13),
    14: (0.0, -2.35417e-02, 5.633787e-03, -6.912547e-04, 5.141182e-05, -2.450467e-06, 7.47163e-08, -1.400573e-09, 1.464575e-11, -6.526407e-14),
    15: (-9.297706, -1.494949e-02, 2.106923e-03, -1.634211e-04, 7.457432e-06, -1.936313e-07, 2.279829e-09, 7.092878e-12, -4.529958e-13, 3.223119e-15),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US12050307B2/example-1")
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
