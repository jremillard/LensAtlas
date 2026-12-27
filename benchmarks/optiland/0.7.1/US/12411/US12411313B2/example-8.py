"""US12411313B2/example-8: wide-angle lens, 17 elements, 14.03 mm, f/1.44. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 11
EPD = 14.03 / 1.44

ROWS = [  # radius, thickness, (index, Abbe number)
    (821.0545, 2.3, (1.51633, 64.06)),  # 1
    (30.4417, 6.2185, None),
    (51.8054, 0.87, (1.437, 95.1)),
    (13.6882, 9.4201, None),
    (-27.868, 0.97, (1.437, 95.1)),  # 5
    (43.5386, 6.4971, (1.91082, 35.25)),
    (-28.7894, 0.5049, None),
    (-24.1598, 0.89, (1.7888, 28.43)),
    (83.9736, 2.1881, (1.84926, 39.01)),
    (-84.9876, 3.0, None),  # 10
    (INF, 4.3436, None),  # 11: stop
    (32.5627, 2.855, (1.4971, 81.56)),
    (359.1233, 5.0599, None),
    (-74.4764, 0.96, (1.59551, 39.24)),
    (32.3168, 4.0968, (1.59522, 67.73)),  # 15
    (-102.5765, 2.6, None),
    (22.2017, 8.3367, (1.55032, 75.5)),
    (-22.8058, 1.0, (2.0509, 26.94)),
    (-47.8982, 0.1002, None),
    (53.3079, 3.6659, (1.95906, 17.47)),  # 20
    (-71.0829, 0.1285, None),
    (60.3153, 4.0798, (1.437, 95.1)),
    (-35.3234, 0.9, (1.95906, 17.47)),
    (102.0111, 2.6105, None),
    (-169.3517, 1.32, (1.85135, 40.1)),  # 25
    (295.2912, 3.0, None),
    (-108.8425, 1.01, (1.88475, 22.2)),
    (-278.0229, 1.3737, (1.96291, 31.71)),
    (-128.6519, 8.0, None),
    (INF, 2.85, (1.5168, 64.2)),  # 30
    (INF, 1.0894, None),
]

ASPHERES = {  # surface: K, A3, A4, ... A20
    1: (0.0, 0.0, 4.2278125e-04, -8.6554351e-05, 5.7064728e-06, 7.0949074e-07, -1.2255298e-07, -3.0635783e-10, 9.6564862e-10, -3.0066674e-11, -3.9482581e-12, 2.0952238e-13, 8.1253196e-15, -6.5801237e-16, -4.9826113e-18, 1.0205113e-18, -8.4538384e-21, -6.3306056e-22, 1.1317018e-23),
    2: (0.0, 0.0, 3.1769113e-04, -1.7761441e-05, -1.0329265e-05, 1.6177502e-06, 1.3556798e-07, -3.8266628e-08, -4.5585086e-10, 4.6159988e-10, -7.6746741e-12, -3.1912275e-12, 1.0053391e-13, 1.2783667e-14, -5.159474e-16, -2.7627457e-17, 1.2729606e-18, 2.4951131e-20, -1.2469082e-21),
    12: (0.0, 1.2548636e-20, 2.4964344e-07, 2.2405454e-06, -6.4630061e-07, 1.3449467e-08, 2.3913625e-08, -3.3967141e-09, -2.7738083e-10, 9.8151602e-11, -1.6996923e-12, -1.3565272e-12, 7.6953592e-14, 1.0123123e-14, -8.165129e-16, -3.9291088e-17, 3.903727e-18, 6.2101646e-20, -7.2949051e-21),
    13: (0.0, -1.291012e-20, 5.2156268e-06, 2.7555773e-06, -1.0147952e-06, 3.7201656e-08, 4.4604628e-08, -6.6044119e-09, -8.1129667e-10, 2.2477109e-10, 3.6717186e-12, -3.7804207e-12, 9.3546454e-14, 3.4803683e-14, -1.6189079e-15, -1.6789364e-16, 1.0063481e-17, 3.3239302e-19, -2.2965999e-20),
    25: (0.0, 1.5476966e-19, 5.5344056e-05, -5.4908358e-05, 1.2043852e-05, 1.4885143e-06, -7.1115667e-07, -2.595887e-09, 1.8559849e-08, -6.4629421e-10, -2.6525409e-10, 1.3327363e-11, 2.1963901e-12, -1.137166e-13, -1.0816518e-14, 4.2162874e-16, 3.3059195e-17, -4.6645071e-19, -5.8191108e-20),
    26: (0.0, -1.2337303e-18, 1.4883199e-04, -4.9620317e-05, 1.6198288e-06, 4.5719955e-06, -6.4636867e-07, -1.5906191e-07, 3.3276624e-08, 2.4357616e-09, -8.2360564e-10, -2.5851095e-12, 1.0747549e-11, -4.0758341e-13, -6.7212713e-14, 4.8691194e-15, 1.0788276e-16, -1.7936046e-17, 4.3141151e-19),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US12411313B2/example-8")
lens.surfaces.add(index=0, thickness=INF)
for i, (radius, thickness, glass) in enumerate(ROWS, start=1):
    extra = {}
    if i in ASPHERES:
        conic, *terms = ASPHERES[i]
        extra = {
            "surface_type": "odd_asphere",
            "conic": conic,
            "coefficients": [0.0, 0.0, *terms],  # starts with r^1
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
# From surface 29, the last one with power, with the plates as thickness / index.
out["bf"] = paraxial_focus(lens) + (
    sum(t / (glass[0] if glass else 1) for _, t, glass in ROWS[28:-1])
)
print(json.dumps(out))
