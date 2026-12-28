"""US10274703B1/embodiment-2: wide-angle lens, 6 elements, 3.37 mm, f/2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 3.37 / 2
HALF_FIELD = 46.18

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.717, None),  # 1: stop
    (2.522, 0.545, (1.535, 48.21)),
    (2.826, 0.036, None),
    (1.954, 0.3, (1.514, 70)),
    (4.922, 0.37, None),  # 5
    (-67.908, 0.255, (1.7978, 70)),
    (-12.792, 0.146, None),
    (-2.739, 0.721, (1.53, 70)),
    (-1.546, 0.317, None),
    (-4.614, 0.184, (1.7183, 24.99)),  # 10
    (-8.705, 0.298, None),
    (2.049, 0.802, (1.64, 27.42)),
    (1.315501, 0.422, None),
    (INF, 0.171, (1.5168, 64.17)),
    (INF, 0.396, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (0.33507, -1.8970544e-02, 9.3083e-04, -2.195256e-02, 1.385774e-02, -6.642294e-03, 1.862817e-03, 2.97e-04),
    3: (-0.48624, -8.674597e-02, 1.371533e-02, 9.121212e-03, -6.784253e-03, -1.7393977e-02, 1.20691e-02, 6.036245e-03),
    4: (-8.3816, 2.1033184e-02, 1.01644e-01, 9.1591225e-02, 6.6049331e-02, -1.4502183e-01, -1.087419e-01, -1.2315815e-01),
    5: (30.594, 7.934898e-03, 4.0529784e-02, 7.9122511e-02, 1.8980958e-01, 2.6258756e-02, -2.7798276e-01, -9.89e-01),
    6: (-867750.0, -4.3105987e-02, -5.3388761e-02, -7.8184403e-02, -7.796527e-03, 4.1459957e-02, 2.1386921e-02, 3.494888e-03),
    7: (124.08, -4.810257e-02, 5.869031e-02, -1.5886485e-01, 1.7167711e-01, -9.4666619e-02, 1.97661e-02, -5.28733e-05),
    8: (2.6124, 2.854764e-03, 5.8107551e-02, 6.5242858e-02, -6.3009431e-02, -1.2929373e-02, 2.4090372e-02, -5.67e-03),
    9: (-0.22622, -1.43714e-03, -7.7685081e-02, 1.2958019e-01, -1.0025777e-01, 4.0282456e-02, -4.946997e-03, 2.48e-05),
    10: (-5.2694, 7.0422463e-02, -2.1770611e-01, 3.7440505e-01, -4.5217256e-01, 3.0905235e-01, -1.12e-01, 1.6078529e-02),
    11: (-13.637, -1.0052878e-01, 2.2179569e-01, -2.7153619e-01, 1.7586072e-01, -6.4666214e-02, 1.2638759e-02, -1.02e-03),
    12: (-27.325, -1.0052878e-01, 3.3238795e-02, -2.377928e-03, -2.18546e-04, 2.13675e-05, 8.09697e-06, -1.11e-06),
    13: (-8.2565, -1.3924476e-01, 1.6753431e-02, -3.305935e-03, 3.41e-04, -1.81e-05, 4.51e-07, 2.27e-09),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US10274703B1/embodiment-2")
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
