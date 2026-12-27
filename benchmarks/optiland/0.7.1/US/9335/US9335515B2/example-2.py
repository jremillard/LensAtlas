"""US9335515B2/example-2: miniature camera lens, 5 elements, 3.848 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 3.848 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, 0.05, None),  # 1: stop
    (1.75161, 0.439, (1.544, 55.9)),
    (12.25931, 0.412, None),
    (-23.22209, 0.208, (1.65, 21.4)),
    (7.92927, 0.445, None),  # 5
    (-86.14692, 0.25, (1.65, 21.4)),
    (-201.27697, 0.247, None),
    (-3.30462, 0.385, (1.544, 55.9)),
    (-1.14727, 0.688, None),
    (4.96226, 0.224, (1.544, 55.9)),  # 10
    (1.11332, 0.691, None),
    (INF, 0.25, (1.516, 64.1)),
    (INF, 0.25, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    2: (-4.5365021, 1.1285882e-01, -4.8017018e-02, 3.2599614e-02, -2.0024485e-02, 1.8442589e-03, 6.4026671e-03),
    3: (-37.699323, 1.7079236e-02, 9.4313965e-03, -3.4179879e-02, 2.7074502e-02, -7.6783689e-03, 3.4033187e-03),
    4: (12.358635, 1.4322795e-02, -6.4003076e-03, 4.8296732e-02, -6.4369897e-02, 6.204132e-02, -2.0492381e-02),
    5: (44.108619, 2.7309842e-02, -2.2229977e-02, 2.1612405e-02, -2.2130193e-02, 2.0921631e-02, -1.9451429e-03),
    6: (0.0, -2.5035469e-02, -3.962156e-02, 4.7274098e-02, -4.0215712e-02, 5.2917427e-03, 0.0),
    7: (0.0, -4.5920268e-02, -2.9968978e-02, 1.5822161e-02, -5.8763666e-03, 1.0830125e-03, 0.0),
    8: (5.4061055, 1.4809347e-04, 7.8501346e-03, -3.0527999e-02, 2.633091e-02, -6.4243635e-03, 1.232065e-03),
    9: (-2.9385782, -2.8351978e-02, 3.4943114e-02, -1.6109962e-02, 5.2752503e-03, -7.7346909e-04, 6.195305e-05),
    10: (-157.77152, -1.2809318e-02, -6.4722711e-03, 1.686762e-03, -6.8141909e-05, -9.5279539e-06, 6.4772926e-07),
    11: (-5.1076959, -3.4979884e-02, 4.6500731e-03, -9.1617816e-04, 1.0554039e-04, -1.0018056e-05, 3.3228184e-07),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US9335515B2/example-2")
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
