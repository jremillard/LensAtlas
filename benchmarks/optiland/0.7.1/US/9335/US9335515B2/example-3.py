"""US9335515B2/example-3: miniature camera lens, 5 elements, 4.107 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 3
EPD = 4.107 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius, thickness, (index, Abbe number)
    (1.33019, 0.64, (1.544, 55.9)),  # 1
    (13.00576, 0.017, None),
    (INF, 0.11, None),  # 3: stop
    (-19.96283, 0.208, (1.64, 23.3)),
    (4.70931, 0.538, None),  # 5
    (-9.00005, 0.421, (1.634, 23.8)),
    (-11.58373, 0.4, None),
    (-2.42579, 0.42, (1.544, 55.9)),
    (-1.14676, 0.25, None),
    (6.33446, 0.4, (1.535, 56.3)),  # 10
    (1.09842, 0.432, None),
    (INF, 0.259, (1.517, 64.2)),
    (INF, 0.396, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    1: (-3.7167344, 1.8392851e-01, -7.8750441e-02, 4.5349405e-02, -5.0208953e-02, 3.5542652e-03, -4.5175404e-03),
    2: (23.828906, -6.9417152e-02, 2.3082245e-04, 5.0665709e-03, -4.2681101e-03, 7.9636336e-03, -6.1201512e-03),
    4: (17.177004, -3.6526402e-03, 9.1105812e-02, 1.3566591e-01, -1.9314281e-01, 1.1905923e-01, 2.423066e-02),
    5: (32.354754, 3.90404e-02, 1.2597996e-01, 7.8395955e-02, -2.0296054e-01, 2.1861946e-01, -1.6436999e-01),
    6: (56.263834, -1.4879486e-01, -6.6483424e-02, 1.738544e-01, -1.7575461e-01, -1.2856326e-02, 0.0),
    7: (87.655006, -1.784685e-01, 1.1792987e-02, 3.1098349e-02, -8.1888972e-03, -2.9300623e-03, 0.0),
    8: (2.1367076, -1.2716327e-01, 7.0799416e-04, -4.8421185e-02, 6.4425772e-02, -2.2918373e-02, 4.2840387e-03),
    9: (-4.7390047, -8.9905701e-02, 4.5136174e-02, -3.7459976e-02, 1.288349e-02, -2.2243605e-03, 3.245502e-04),
    10: (-393.78092, -1.744742e-03, -1.1454395e-02, 3.1374807e-03, -1.6369555e-04, -2.3908018e-05, 2.2765469e-06),
    11: (-8.209754, -3.7846008e-02, 6.5017518e-03, -1.6411915e-03, 2.8889599e-04, -3.0102587e-05, 1.518082e-06),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US9335515B2/example-3")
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
