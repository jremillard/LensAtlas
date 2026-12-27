"""US8654242B2/example-3: miniature camera lens, 5 elements, 4.172 mm, f/2.81. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 3
EPD = 4.172 / 2.81

ROWS = [  # radius, thickness, (index, Abbe number)
    (1.748, 0.745, (1.5447, 56.15)),  # 1
    (-19.56, 0.021, None),
    (INF, 0.06, None),  # 3: stop
    (8.299, 0.3, (1.632, 23.41)),
    (2.338, 0.526, None),  # 5
    (-6.98, 0.842, (1.5447, 56.15)),
    (-1.881, 0.316, None),
    (-1.649, 0.556, (1.5447, 56.15)),
    (-1.137, 0.445, None),
    (-1.497, 0.4, (1.5447, 56.15)),  # 10
    (5.41, 0.3, None),
    (INF, 0.3, (1.51633, 64.14)),
    (INF, 0.289, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    1: (0.15766, -1.4963e-03, 4.8359e-03, -1.3113e-02, -4.3792e-03, 3.1241e-02, -2.5907e-02),
    2: (-25.456, 4.3701e-02, -6.4451e-02, 2.3148e-02, 2.3833e-02, -1.5489e-01, 9.9605e-02),
    4: (12.894, 3.131e-03, 8.6051e-03, -1.9821e-01, 2.9891e-01, -2.1295e-01, -2.0786e-02),
    5: (-3.37, 2.6003e-02, 6.1884e-02, -1.6311e-01, 2.217e-01, -1.1659e-01, -6.3095e-03),
    6: (0.82099, -4.138e-02, -4.5417e-02, 2.5176e-02, 3.5102e-02, -8.0497e-02, 4.4465e-02),
    7: (0.19392, -2.8552e-03, -2.4011e-02, 1.1594e-02, -5.7039e-03, -6.2721e-03, 4.4606e-03),
    8: (0.3424, -4.3883e-02, 6.1029e-02, -5.7459e-03, -3.7261e-03, -1.0637e-03, 2.3848e-03),
    9: (-1.6292, -6.8873e-02, 4.2844e-02, -4.1365e-03, 2.0662e-03, -4.1222e-04, -6.7005e-05),
    10: (-1.6831, -5.0598e-02, 2.9098e-02, -1.5805e-03, -1.0577e-03, 2.2674e-04, -1.4088e-05),
    11: (3.7594, -7.7861e-02, 1.6464e-02, -3.0191e-03, 4.2424e-04, -4.8571e-05, 2.2523e-06),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US8654242B2/example-3")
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
lens.wavelengths.add(WAVELENGTH, is_primary=True)


def paraxial_focus(lens):
    """Distance from the last surface of the table, for light parallel to the axis."""
    y, u = lens.paraxial.marginal_ray()
    return -value(y[-2]) / value(u[-2])


out = {"f": value(lens.paraxial.f2())}
# From surface 11, the last one with power, with the plates as thickness / index.
out["bf"] = paraxial_focus(lens) + (
    sum(t / (glass[0] if glass else 1) for _, t, glass in ROWS[10:-1])
)
print(json.dumps(out))
