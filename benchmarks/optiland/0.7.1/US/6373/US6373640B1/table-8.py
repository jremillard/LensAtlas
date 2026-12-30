"""Camera viewfinder through the lens with erector, wide angle, second version. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 30
EPD = 1.0  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (0.0, 0.000688, 2.6056e-05, -2.354e-06, 6.1824e-08),
    4: (0.0, 0.000418, 5.7715e-05, -5.2267e-06, 1.1921e-07),
    5: (0.0, 0.001894, 6.2928e-05, -5.7992e-06, 1.4496e-07),
    6: (0.0, 0.000768, 1.3743e-06, -1.8943e-06, 2.1847e-08),
    10: (0.0, -0.001532, 9.3532e-06, -8.0189e-07, 8.3468e-08),
    11: (-1.0, -0.001127, -2.3637e-05, 5.1934e-07, 2.1492e-08),
    12: (0.0, -0.000926, -2.945e-05, 7.5574e-07, 1.4333e-09),
    13: (0.0, 0.000198, 2.1728e-05, -3.0731e-07, 1.4342e-08),
    14: (0.651558, -0.002636, 0.000595, -8.0327e-05, 3.1929e-06),
    15: (0.0, 0.002612, 0.000407, -8.8695e-05, 5.3038e-06),
    19: (0.0, -0.003164, -0.000108, -3.4837e-05, 2.0711e-06),
    20: (0.0, -1.4113e-06, 1.166e-06, -3.0281e-05, 4.0762e-06),
    24: (0.0, -0.013526, -0.00076, 5.0699e-05, 5.3031e-05),
    25: (0.0, -0.001338, 0.000892, -2.7895e-05, 3.0407e-05),
    26: (0.0, 0.000901, 0.006055, -0.001036, 0.000419),
    27: (0.0, -0.000358, 0.000479, -4.1519e-05, 4.1619e-06),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (21.428322, 0.9, 1.622861),  # 1
    (5.264807, 1.8, None),
    (25.88634, 2.3, 1.590088),
    (-13.147298, 0.9, None),
    (-5.586438, 0.9, 1.492067),  # 5
    (-21.017589, 14.716078, None),
    (INF, 0.507589, None),
    (8.797807, 1.685317, 1.518721),
    (INF, 2.806641, None),
    (-11.48177, 0.8, 1.590088),  # 10
    (9.519598, 0.2949, None),
    (7.892082, 2.4, 1.492067),
    (-6.194107, 10.5, None),
    (4.68369, 2.0, 1.492067),
    (-11.658735, 0.098643, None),  # 15
    (13.470819, 0.5, 1.812646),
    (4.443796, 2.123842, None),
    (INF, 12.3, None),
    (3.511585, 2.311483, 1.492067),
    (-11.720395, 0.1, None),  # 20
    (119.755418, 1.0, 1.812634),
    (3.44173, 1.860835, 1.518721),
    (25.524272, 4.138714, None),
    (-6.491437, 1.9988, 1.492067),
    (-2.577963, 2.667953, None),  # 25
    (-2.00024, 4.750643, 1.492067),
    (-3.40154, 20.910131, None),
    (19.06, 2.356339, 1.716158),
    (-19.06, 19.0, None),
    (INF, 0.0, None),  # 30
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6373640B1/table-8")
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
