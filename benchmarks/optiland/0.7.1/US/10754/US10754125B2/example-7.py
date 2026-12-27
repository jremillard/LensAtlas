"""US10754125B2/example-7: wide-angle lens, 5 elements, 2.81 mm, f/1.8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 2.81 / 1.8
HALF_FIELD = 50.0

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.0325, None),  # 1: stop
    (2.6482, 0.4779, (1.544, 55.86)),
    (21.3167, 0.2448, None),
    (4.4669, 0.4057, (1.535, 55.66)),
    (-26.302, 0.2268, None),  # 5
    (-2.0213, 0.3, (1.661, 20.37)),
    (-13.4597, 0.0208, None),
    (-10.3341, 0.4783, (1.544, 55.86)),
    (-2.0235, 0.02, None),
    (INF, 0.36, (1.661, 20.37)),  # 10
    (INF, 0.0264, None),
    (0.7824, 0.4857, (1.535, 55.66)),
    (0.6782, 0.5, None),
    (INF, 0.21, (1.517, 64.2)),
    (INF, 0.5669, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (2.472955, -9.148951e-02, -1.003969e-02, -1.175108e-01, 0.0, 0.0, 0.0, 0.0),
    3: (0.0, -1.626906e-01, -1.270262e-01, 6.505164e-02, -2.950093e-02, 0.0, 0.0, 0.0),
    4: (-1.0, -1.643676e-01, -1.405476e-02, -4.758153e-01, 3.91398e-01, 0.0, 0.0, 0.0),
    5: (-0.9999999, -1.499051e-01, -8.795773e-03, -5.995714e-01, 6.759232e-01, -1.271616e-01, 2.139518e-02, -3.626468e-02),
    6: (-1.0, -5.78455e-01, 1.580392e+00, -4.789919e+00, 9.854858e+00, -1.118269e+01, 6.626144e+00, -1.60428e+00),
    7: (0.0, -2.334739e-02, -2.640383e-02, -1.621203e+00, 4.023703e+00, -3.926083e+00, 1.752123e+00, -2.944286e-01),
    8: (-12.32784, 6.13763e-01, -1.040908e+00, 8.735916e-01, -4.017928e-01, 8.951159e-02, -2.211894e-03, -2.863722e-03),
    9: (-33.60798, -2.488437e-01, 1.20818e+00, -1.912512e+00, 1.470622e+00, -6.01995e-01, 1.267435e-01, -1.088079e-02),
    10: (0.0, 7.583641e-01, -1.191706e+00, 1.064228e+00, -6.563438e-01, 2.467789e-01, -4.839913e-02, 3.72305e-03),
    11: (0.0, 5.726725e-01, -7.104699e-01, 4.208414e-01, -1.561038e-01, 3.653295e-02, -4.788211e-03, 2.605478e-04),
    12: (-2.148448, -2.862441e-01, 4.4757e-02, 1.595003e-02, -5.046308e-03, 2.044365e-04, 5.760857e-05, -4.902575e-06),
    13: (-2.508419, -2.262405e-01, 1.007643e-01, -2.624835e-02, 3.943571e-03, -3.099407e-04, 7.457861e-06, 2.946515e-07),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US10754125B2/example-7")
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
