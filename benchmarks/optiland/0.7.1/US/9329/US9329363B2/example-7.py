"""US9329363B2/example-7: miniature camera lens, 5 elements, 3.909 mm, f/2.4. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 3.909 / 2.4

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.114, None),  # 1: stop
    (2.00699, 0.782, (1.54488, 54.87)),
    (-3.06209, 0.102, None),
    (-7.23751, 0.305, (1.63351, 23.63)),
    (4.22966, 0.467, None),  # 5
    (-1.46757, 0.453, (1.54488, 54.87)),
    (-1.06226, 0.1, None),
    (-33.22561, 0.394, (1.63351, 23.63)),
    (-245.96706, 0.312, None),
    (5.05923, 0.55, (1.54488, 54.87)),  # 10
    (1.46783, 0.5, None),
    (INF, 0.21, (1.5168, 64.2)),
    (INF, 0.532, None),
]

ASPHERES = {  # surface: K, A4, A5, A6, A7, A8, A9
    2: (-9.8745876, -1.6503152e-02, 8.3395354e-01, -2.5971182e+00, 3.603265e+00, -2.5406219e+00, 6.3075225e-01),
    3: (6.5237733, -2.9250719e-02, 2.5141911e-01, -1.7553789e+00, 3.3714603e+00, -2.7533548e+00, 8.4634195e-01),
    4: (-21.000005, 8.6379225e-02, 8.2639383e-02, -1.4829539e+00, 2.6997139e+00, -1.7669708e+00, 4.3307841e-01),
    5: (-21.000007, 2.2490019e-01, -3.2380897e-01, 5.1927483e-01, -8.3394954e-01, 7.6550471e-01, -2.116372e-01),
    6: (-2.6186042, -3.5223195e-02, -1.6043872e-02, 4.7761051e-01, -6.4578307e-01, 4.2517736e-01, -1.3899374e-01),
    7: (-4.5511233, -2.7638525e-01, 2.9647131e-01, 8.3181862e-02, -4.0839633e-01, 5.3017376e-01, -2.2680033e-01),
    8: (-21.000007, 1.7229206e-01, -3.8839044e-01, 5.0323344e-01, -4.1459313e-01, 1.8608912e-01, -3.3776365e-02),
    9: (19.000009, 1.7331928e-04, -2.0932579e-01, 4.627526e-01, -4.2297352e-01, 1.7831139e-01, -2.8477497e-02),
    10: (3.6168016, -1.9460245e-01, -1.3858203e-01, 4.5770968e-01, -3.5494081e-01, 1.2233297e-01, -1.6315231e-02),
    11: (-5.9482841, -1.761658e-01, 1.6202473e-01, -6.7435584e-02, 1.4183206e-02, -1.4375223e-03, 4.4010808e-05),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US9329363B2/example-7")
lens.surfaces.add(index=0, thickness=INF)
for i, (radius, thickness, glass) in enumerate(ROWS, start=1):
    extra = {}
    if i in ASPHERES:
        conic, *terms = ASPHERES[i]
        extra = {
            "surface_type": "odd_asphere",
            "conic": conic,
            "coefficients": [0.0, 0.0, 0.0, *terms],  # starts with r^1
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
