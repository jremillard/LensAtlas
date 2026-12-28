"""US12050307B2/example-3: wide-angle lens, 7 elements, 6.82 mm, f/1.94. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 6.82 / 1.94
HALF_FIELD = 49.1

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.4784, None),  # 1: stop
    (2.8413, 0.7023, (1.535, 55.69)),
    (5.9988, 0.4904, None),
    (22.4527, 0.7494, (1.535, 55.69)),
    (-6.2266, 0.0502, None),  # 5
    (-12.4304, 0.3602, (1.671, 19.24)),
    (108.8001, 0.5637, None),
    (-8.0973, 0.5901, (1.671, 19.24)),
    (-7.707, 0.656, None),
    (16.1912, 0.6906, (1.535, 55.69)),  # 10
    (37.091, 0.3079, None),
    (7.8149, 0.7046, (1.588, 28.36)),
    (7.6001, 0.3872, None),
    (7.7741, 0.7952, (1.567, 37.4)),
    (2.5832, 0.809, None),  # 15
    (INF, 0.15, (1.517, 64.2)),
    (INF, 0.2889, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    2: (-1.046023, 2.573262e-03, 2.266681e-03, -5.244558e-03, 5.493053e-03, -3.833898e-03, 1.701666e-03, -4.783858e-04, 7.709703e-05, -5.353122e-06),
    3: (0.3720308, -3.830425e-03, -2.014678e-03, -2.55024e-05, 8.746401e-04, -1.718582e-03, 1.385651e-03, -5.84689e-04, 1.291317e-04, -1.151796e-05),
    4: (0.0, -1.224317e-02, 1.057446e-03, -4.542205e-03, 5.337644e-03, -4.110822e-03, 2.091345e-03, -6.447294e-04, 1.111657e-04, -8.263287e-06),
    5: (0.0, -2.865685e-02, 2.650541e-02, -4.15327e-02, 4.137365e-02, -2.622369e-02, 1.064615e-02, -2.684794e-03, 3.826202e-04, -2.348177e-05),
    6: (0.0, -1.459058e-02, 2.414599e-02, -4.239072e-02, 4.264047e-02, -2.719824e-02, 1.123574e-02, -2.921226e-03, 4.369901e-04, -2.853305e-05),
    7: (0.0, 5.37604e-03, -8.828127e-03, 1.274631e-02, -1.741377e-02, 1.442221e-02, -7.361104e-03, 2.275521e-03, -3.914106e-04, 2.900917e-05),
    8: (0.0, -9.933968e-03, -6.326461e-04, -5.753366e-03, 9.845765e-03, -9.362371e-03, 5.087554e-03, -1.621976e-03, 2.801044e-04, -2.021378e-05),
    9: (0.0, -4.706282e-03, -1.004688e-02, 1.066154e-02, -8.007007e-03, 3.852112e-03, -1.159668e-03, 2.088425e-04, -2.026051e-05, 8.049299e-07),
    10: (0.0, 1.739564e-02, -9.239851e-03, 1.697049e-03, -2.868862e-04, 2.416902e-05, 3.552703e-06, -1.222406e-06, 1.235489e-07, -4.302326e-09),
    11: (0.0, 3.595959e-02, -1.232414e-02, 2.303377e-03, -3.224072e-04, 3.533388e-05, -2.937145e-06, 1.6604e-07, -5.452488e-09, 7.704998e-11),
    12: (0.0, 2.001957e-02, -1.291958e-02, 2.755352e-03, -3.580722e-04, 3.011929e-05, -1.622428e-06, 5.38208e-08, -1.000269e-09, 7.968124e-12),
    13: (0.0, 2.234121e-02, -1.129767e-02, 2.253351e-03, -2.770074e-04, 2.213618e-05, -1.142122e-06, 3.643338e-08, -6.496483e-10, 4.932844e-12),
    14: (-0.00278991, -3.505276e-02, 7.404991e-03, -8.858489e-04, 6.715082e-05, -3.335271e-06, 1.070469e-07, -2.123173e-09, 2.358329e-11, -1.120769e-13),
    15: (-7.300211, -1.75549e-02, 2.332097e-03, -1.826118e-04, 9.636623e-06, -3.529296e-07, 8.757096e-09, -1.394806e-10, 1.284237e-12, -5.19952e-15),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US12050307B2/example-3")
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
