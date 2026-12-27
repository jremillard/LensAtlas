"""US8654242B2/example-10: miniature camera lens, 5 elements, 3.826 mm, f/2.81. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 3
EPD = 3.826 / 2.81
HALF_FIELD = 37.552

ROWS = [  # radius, thickness, (index, Abbe number)
    (2.794, 0.597, (1.5447, 56.15)),  # 1
    (-15.241, 0.033, None),
    (INF, 0.06, None),  # 3: stop
    (2.06, 0.3, (1.632, 23.41)),
    (1.292, 0.604, None),  # 5
    (5.256, 1.076, (1.5447, 56.15)),
    (-2.528, 0.218, None),
    (-1.234, 0.453, (1.632, 23.41)),
    (-1.133, 0.411, None),
    (7.226, 0.648, (1.632, 23.41)),  # 10
    (1.418, 0.499, None),
    (INF, 0.3, (1.51633, 64.14)),
    (INF, 0.25, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    1: (0.69209, 5.2106e-03, 1.4389e-02, -4.7556e-02, 1.0714e-01, -9.2454e-02, 3.2977e-02),
    2: (12.11, -2.9709e-02, 2.3913e-01, -4.2925e-01, 6.4063e-01, -6.4759e-01, 3.4145e-01),
    4: (-9.7334, -7.9196e-02, 1.8988e-01, -7.6588e-02, -3.7412e-01, 7.5641e-01, -4.3044e-01),
    5: (-3.7509, -4.3905e-02, 7.8331e-02, 1.5738e-03, -1.5496e-01, 2.2392e-01, -1.0266e-01),
    6: (12.084, -1.8387e-02, -2.1808e-02, 2.7119e-02, -2.6987e-02, 9.516e-03, -1.112e-03),
    7: (-0.50031, -1.3089e-02, 1.6455e-02, -1.9307e-02, 1.0697e-02, -3.9845e-03, 6.6084e-04),
    8: (-0.57182, 4.8335e-02, 4.7253e-02, -3.2998e-03, -3.132e-03, 1.1277e-03, -1.2406e-04),
    9: (-2.5945, -7.6929e-02, 5.4855e-02, -5.1051e-03, 1.6342e-03, -1.0678e-03, 1.305e-04),
    10: (-30.0, -1.3156e-01, 3.2407e-02, -2.2211e-03, -9.0932e-04, 1.6975e-04, -6.3405e-07),
    11: (-5.7247, -7.0789e-02, 2.2784e-02, -5.7758e-03, 9.2623e-04, -8.7481e-05, 3.6677e-06),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US8654242B2/example-10")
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


def paraxial_focus(lens):
    """Distance from the last surface of the table, for light parallel to the axis."""
    y, u = lens.paraxial.marginal_ray()
    return -value(y[-2]) / value(u[-2])


def chief_ray_height(lens):
    try:
        return abs(value(lens.trace_generic(0, 1, 0, 0, WAVELENGTH).y))
    except ValueError:  # no chief ray found
        return np.nan


out = {"f": value(lens.paraxial.f2())}
# From surface 11, the last one with power, with the plates as thickness / index.
out["bf"] = paraxial_focus(lens) + (
    sum(t / (glass[0] if glass else 1) for _, t, glass in ROWS[10:-1])
)
out["ih"] = chief_ray_height(lens)
print(json.dumps(out))
