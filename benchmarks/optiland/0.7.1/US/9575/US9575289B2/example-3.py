"""US9575289B2/example-3: miniature camera lens, 5 elements, 3.936 mm, f/2.2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 3
EPD = 3.936 / 2.2

ROWS = [  # radius, thickness, (index, Abbe number)
    (1.5988, 0.732, (1.544, 55.9)),  # 1
    (-15.7333, -0.019, None),
    (INF, 0.072, None),  # 3: stop
    (-11.9013, 0.153, (1.634, 23.8)),
    (4.87313, 0.728, None),  # 5
    (29.71108, 0.267, (1.634, 23.8)),
    (15.56135, 0.386, None),
    (-4.01211, 0.777, (1.544, 55.9)),
    (-1.01578, 0.242, None),
    (-4.15704, 0.639, (1.535, 56.3)),  # 10
    (1.40391, 0.4, None),
    (INF, 0.3, (1.517, 64.2)),
    (INF, 0.206, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    1: (-4.381617, 1.4122919e-01, -7.4477192e-02, 5.4590515e-02, -2.7885171e-02, 2.4476074e-03, -5.0061287e-03),
    2: (-441.5828, -1.712768e-02, 1.4123872e-02, -4.9259127e-02, 7.1883772e-02, -6.815181e-02, 1.9602446e-02),
    4: (-201.2693, 1.3169831e-02, 2.1940212e-02, 7.4104433e-02, -1.6774731e-01, 1.6544316e-01, -5.6931889e-02),
    5: (12.06836, 3.8616711e-02, 8.9732439e-03, 5.7626947e-02, -7.2966385e-02, 6.6088361e-02, 1.2061432e-03),
    6: (428.7046, -1.6154707e-01, -7.6917399e-02, 6.7839125e-02, -7.5061236e-02, 3.62788e-02, 0.0),
    7: (-102.099, -1.1669692e-01, -5.2720979e-02, 3.0356933e-02, -1.0407101e-02, 6.7949244e-03, 0.0),
    8: (6.650593, -6.9529536e-04, 1.3388608e-02, -5.853282e-02, 5.1908415e-02, -1.9657374e-02, 3.0054623e-03),
    9: (-3.823424, -8.8310794e-02, 5.9413377e-02, -3.4655529e-02, 1.2030685e-02, -1.8006271e-03, 6.6474101e-05),
    10: (-50.38361, -2.8008427e-02, -2.4369591e-03, 3.5533289e-03, -3.2022476e-04, -4.4595324e-05, 4.8603428e-06),
    11: (-8.459879, -2.7658921e-02, 7.8991709e-03, -2.1312039e-03, 3.3069609e-04, -2.4156713e-05, 5.5636876e-07),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US9575289B2/example-3")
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
