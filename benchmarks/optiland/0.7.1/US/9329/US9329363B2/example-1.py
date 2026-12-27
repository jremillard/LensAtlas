"""US9329363B2/example-1: miniature camera lens, 5 elements, 3.822 mm, f/2.3. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1  # not given in the patent
EPD = 3.822 / 2.3

ROWS = [  # radius, thickness, (index, Abbe number)
    (1.0, 3.822, None),  # 1: stop
    (2.07496, 0.772, (1.54488, 54.87)),
    (-3.12768, 0.1, None),
    (-9.10366, 0.25, (1.63351, 23.63)),
    (3.95091, 0.577, None),  # 5
    (-1.9789, 0.65, (1.54488, 54.87)),
    (-0.95344, 0.1, None),
    (-6.61197, 0.409, (1.63351, 23.63)),
    (-8.42063, 0.151, None),
    (11.64427, 0.385, (1.54488, 54.87)),  # 10
    (1.19711, 0.5, None),
    (INF, 0.21, (1.5168, 64.2)),
    (INF, 0.603, None),
]

ASPHERES = {  # surface: K, A4, A5, A6, A7, A8, A9
    2: (-9.8570285, -1.8912158e-02, 7.9486439e-01, -2.5741514e+00, 3.7518265e+00, -2.7810905e+00, 7.3051828e-01),
    3: (6.842442, -4.691385e-02, 2.1333975e-01, -1.4924172e+00, 2.9075031e+00, -2.3974118e+00, 7.316548e-01),
    4: (19.000009, 6.7432025e-02, 2.5795604e-02, -1.1289536e+00, 2.0733625e+00, -1.2803948e+00, 2.8126588e-01),
    5: (-21.000009, 2.1209207e-01, -3.2760311e-01, 4.7266878e-01, -6.8444381e-01, 6.3393177e-01, -1.89152e-01),
    6: (-2.9384981, -3.3975307e-02, 7.0409153e-03, 2.3984159e-01, -3.0937989e-01, 1.6929655e-01, -4.1262852e-02),
    7: (-3.8291138, -2.0486853e-01, 2.0677879e-01, 4.5116248e-02, -2.4029155e-01, 2.7222316e-01, -9.8176677e-02),
    8: (-20.997759, 1.702736e-01, -3.4600387e-01, 4.3761298e-01, -3.6166776e-01, 1.5895498e-01, -2.7459149e-02),
    9: (8.6128898, 2.4398183e-02, -1.7480496e-01, 3.5953319e-01, -3.2219248e-01, 1.3114946e-01, -1.9825331e-02),
    10: (16.676169, -1.7291785e-01, -1.0878821e-01, 3.9805247e-01, -3.0786152e-01, 1.0296157e-01, -1.3046393e-02),
    11: (-5.2181001, -2.3965057e-01, 2.5368034e-01, -1.2148981e-01, 2.9013832e-02, -2.7834228e-03, -5.8717234e-05),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US9329363B2/example-1")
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
