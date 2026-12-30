"""Camera viewfinder through the lens with erector, wide angle, with four-piece erector group. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 31
EPD = 1.0  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (0.0, 0.000419, 2.3388e-05, -6.3827e-07, 5.2304e-08),
    4: (0.0, -0.000214, 4.1433e-05, -1.3688e-06, 8.5189e-08),
    5: (0.0, 0.001265, 1.0913e-05, 1.4144e-07, 1.3214e-08),
    6: (0.0, 0.000892, -3.3345e-05, 1.0561e-06, -3.2621e-08),
    10: (0.0, -0.000973, -4.3581e-05, -3.7466e-07, 1.9466e-07),
    11: (-1.0, -0.000564, -6.266e-05, -1.4575e-06, 1.907e-07),
    12: (0.0, -0.000744, -2.8429e-05, -5.7369e-07, 6.9789e-08),
    13: (0.0, 0.000151, 6.0152e-06, 1.5846e-06, -3.2143e-08),
    14: (0.0, -0.017135, -0.004037, 0.00029, -8.3632e-06),
    16: (0.0, 0.00819, -0.001025, 0.000156, -7.7388e-06),
    18: (0.0, -0.012394, -0.002934, 0.000529, -2.7068e-05),
    19: (0.0, -0.016422, -0.002234, 0.000507, -3.599e-05),
    20: (0.0, -0.003164, -0.000108, -3.4837e-05, 2.0711e-06),
    21: (0.0, -1.4113e-06, 1.166e-06, -3.0281e-05, 4.0762e-06),
    25: (0.0, -0.013526, -0.00076, 5.0699e-05, 5.3031e-05),
    26: (0.0, -0.001338, 0.000892, -2.7895e-05, 3.0407e-05),
    27: (0.0, 0.000901, 0.006055, -0.001036, 0.000419),
    28: (0.0, -0.000358, 0.000479, -4.1519e-05, 4.1619e-06),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (26.544055, 0.9, 1.622861),  # 1
    (5.460716, 1.7, None),
    (17.593077, 2.3, 1.590088),
    (-19.036559, 1.0, None),
    (-6.0461, 0.9, 1.492067),  # 5
    (-20.822267, 15.026436, None),
    (INF, 1.183557, None),
    (8.79908, 1.955184, 1.518721),
    (256.496333, 1.929345, None),
    (-11.70029, 0.736296, 1.590088),  # 10
    (10.699288, 0.280512, None),
    (8.786224, 2.1, 1.492067),
    (-6.281592, 16.65832, None),
    (3.893816, 2.595243, 1.590088),
    (-18.282456, 0.09146, None),  # 15
    (113.845821, 0.493136, 1.590088),
    (2.811686, 1.920805, None),
    (2.966438, 0.96264, 1.492067),
    (2.861156, 9.01721, None),
    (3.511585, 2.311483, 1.492067),  # 20
    (-11.720395, 0.1, None),
    (119.755418, 1.0, 1.812634),
    (3.44173, 1.860835, 1.518721),
    (25.524272, 4.138714, None),
    (-6.491437, 1.9988, 1.492067),  # 25
    (-2.577963, 2.66795, None),
    (-2.00024, 4.750643, 1.492067),
    (-3.40154, 20.910131, None),
    (19.187629, 2.356339, 1.716158),
    (-18.940939, 19.0, None),  # 30
    (INF, 0.0, None),  # 31
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6373640B1/table-7")
    lens.surfaces.add(index=0, thickness=distance)
    for i, (radius, thickness, index) in enumerate(table, start=1):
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
            material=IdealMaterial(index) if index else "air",
            is_stop=i == min(STOP, len(table)),
            **extra,
        )
    lens.surfaces.add(index=len(table) + 1)
    lens.set_aperture("EPD", EPD)
    lens.fields.set_type("angle")
    lens.fields.add(y=0)
    lens.fields.add(y=1)
    lens.wavelengths.add(WAVELENGTH, is_primary=True)
    return lens


def angular_magnification(lens):
    """Paraxial, for the ray through the middle of the stop, the pupil of the eye."""
    _, u = lens.paraxial.chief_ray()
    return abs(value(u[-2]) / value(u[0]))


out = {}
lens = build(ROWS)
out["gamma"] = angular_magnification(lens)
print(json.dumps(out))
