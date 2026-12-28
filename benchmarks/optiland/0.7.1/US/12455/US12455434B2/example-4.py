"""US12455434B2/example-4: miniature camera lens, 8 elements, 7.757 mm, f/2.29. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 7.757 / 2.29
HALF_FIELD = 36.8

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.25, None),  # 1: stop
    (2.555, 0.658, (1.544, 56.44)),
    (7.532, 0.057, None),
    (4.032, 0.303, (1.671, 19.24)),
    (2.795, 0.157, None),  # 5
    (5.524, 0.849, (1.544, 56.44)),
    (40.869, 0.685, None),
    (152.78, 0.3, (1.544, 56.44)),
    (13.807, 0.525, None),
    (-7.327, 0.426, (1.671, 19.24)),  # 10
    (-7.337, 0.333, None),
    (-5.287, 0.337, (1.567, 37.4)),
    (-7.647, 0.08, None),
    (9.073, 0.505, (1.535, 55.69)),
    (6.354, 0.165, None),  # 15
    (2.687, 0.695, (1.535, 55.69)),
    (2.296, 0.4, None),
    (INF, 0.21, (1.517, 64.2)),
    (INF, 1.435, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    2: (-0.8041223, 2.563412e-03, 4.684377e-03, -1.112776e-04, -6.527756e-03, 8.246715e-03, -4.952837e-03, 1.611572e-03, -2.739476e-04, 1.865646e-05),
    3: (0.0, -2.191834e-02, 4.610173e-02, -3.563837e-02, 8.864263e-03, 8.242784e-03, -8.517289e-03, 3.500286e-03, -7.279884e-04, 6.200382e-05),
    4: (-1.02044, -4.489529e-02, 5.231442e-02, -4.236099e-02, 1.405475e-02, 6.57695e-03, -8.379394e-03, 3.499425e-03, -7.035453e-04, 5.632902e-05),
    5: (-3.437716, -4.699672e-03, 1.634454e-02, -3.330982e-02, 5.849684e-02, -6.360834e-02, 4.273037e-02, -1.699744e-02, 3.632065e-03, -3.210952e-04),
    6: (0.0, 2.15233e-02, -1.581784e-02, 3.078319e-02, -2.189648e-02, 3.287472e-03, 6.558575e-03, -4.802739e-03, 1.312553e-03, -1.29912e-04),
    7: (0.0, -6.459334e-03, 2.850194e-02, -5.76679e-02, 7.219855e-02, -5.13965e-02, 1.910043e-02, -2.147183e-03, -6.560082e-04, 1.615323e-04),
    8: (0.0, -5.597766e-02, 1.471152e-03, -1.206084e-02, 1.454392e-02, -9.386875e-03, 1.161103e-03, 2.092218e-03, -1.171901e-03, 1.899303e-04),
    9: (0.0, -5.427419e-02, 1.247207e-02, -8.370736e-03, -6.850737e-03, 1.903324e-02, -1.665551e-02, 7.507429e-03, -1.741773e-03, 1.647074e-04),
    10: (0.0, -6.866487e-02, 4.213314e-02, -1.880943e-02, -1.014487e-03, 7.027038e-03, -3.999614e-03, 1.006803e-03, -1.032602e-04, 9.727567e-07),
    11: (0.0, -7.286291e-02, 4.949878e-02, -2.649478e-02, 4.956404e-03, 3.377294e-03, -2.486502e-03, 6.955289e-04, -9.306251e-05, 4.902462e-06),
    12: (-7.740153, 2.686596e-02, 1.746111e-03, -1.375667e-02, 7.908719e-03, -2.652726e-03, 5.737817e-04, -8.067453e-05, 6.670337e-06, -2.888289e-07),
    13: (-28.64142, 2.624898e-03, 1.597922e-02, -1.002243e-02, 2.417796e-03, -2.283976e-04, -1.641705e-05, 6.111905e-06, -5.52613e-07, 1.760927e-08),
    14: (-3.194244, -2.673414e-02, 1.040712e-02, -6.597095e-03, 2.218891e-03, -4.584987e-04, 5.898958e-05, -4.48772e-06, 1.835325e-07, -3.153753e-09),
    15: (-0.2168468, -2.141577e-03, -2.247186e-03, -1.525199e-03, 7.348085e-04, -1.544061e-04, 1.812692e-05, -1.211355e-06, 4.265602e-08, -6.334678e-10),
    16: (-1.113069, -1.022483e-01, 3.07864e-02, -7.604045e-03, 1.256612e-03, -1.310173e-04, 8.550953e-06, -3.398269e-07, 7.546683e-09, -7.21724e-11),
    17: (-5.747594, -5.422458e-02, 1.289548e-02, -2.665669e-03, 3.707847e-04, -3.272196e-05, 1.818741e-06, -6.208973e-08, 1.196642e-09, -9.884904e-12),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US12455434B2/example-4")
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
