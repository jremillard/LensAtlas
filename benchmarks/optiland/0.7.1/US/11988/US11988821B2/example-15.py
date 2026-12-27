"""US11988821B2/example-15: zoom lens, 27 elements, 19.696 to 44.927 mm, f/2.75. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 31

POSITIONS = {  # focal length, F-number, d19, d27, d30, d36
    1: (19.696, 2.75, 1.499, 8.55, 21.557, 15.993),
    2: (44.927, 2.75, 42.353, 1.538, 1.583, 2.125),
}

ASPHERES = {  # surface: K, A4, A6, ... A20
    1: (0.0, 5.3785669e-06, -4.8494795e-09, 4.8665795e-12, -1.5455508e-15, -3.9697076e-18, 6.9571629e-21, -5.1843073e-24, 1.9354201e-27, -2.9454871e-31),
    3: (0.0, -3.4307937e-06, 3.4167768e-09, -1.866558e-11, 9.015738e-14, -2.893877e-16, 5.8394804e-19, -7.0620203e-22, 4.6662529e-25, -1.2925868e-28),
    12: (0.0, -2.2626731e-08, 1.0227189e-10, 1.0771371e-12, -1.0365097e-14, 3.9609774e-17, -8.3984288e-20, 1.0268104e-22, -6.7903633e-26, 1.8846303e-29),
    48: (0.0, 2.962107e-06, 2.3246759e-09, -6.5317849e-11, 9.5637738e-13, -7.4022324e-15, 3.3372961e-17, -8.666135e-20, 1.1952072e-22, -6.7111424e-26),
}  # fmt: skip


def rows(d19, d27, d30, d36):
    """Surfaces 1 to 50: radius, thickness, (index, Abbe number)."""
    return [
        (203.42644, 2.5, (1.801, 34.97)),  # 1
        (30.99502, 16.45, None),
        (74.76239, 2.0, (2.00069, 25.46)),
        (42.62529, 18.896, None),
        (-53.48118, 1.4, (1.497, 81.54)),  # 5
        (-243.50052, 0.121, None),
        (130.23115, 6.12, (1.66382, 27.35)),
        (-167.03427, 1.556, None),
        (-2279.36265, 1.5, (1.75575, 24.71)),
        (211.29277, 3.011, None),  # 10
        (5554.48783, 6.008, (1.59282, 68.62)),
        (-95.44252, 8.531, None),
        (106.92189, 6.074, (1.497, 81.54)),
        (-369.90146, 3.89, None),
        (127.21849, 1.4, (1.8, 29.84)),  # 15
        (50.3197, 12.21, (1.437, 95.1)),
        (-112.74939, 0.121, None),
        (286.37855, 5.436, (1.6149, 39.88)),
        (-108.5293, d19, None),
        (57.04391, 1.138, (1.90043, 37.37)),  # 20
        (27.09299, 7.42, None),
        (-118.41411, 0.81, (1.437, 95.1)),
        (29.4946, 4.972, (1.85025, 30.05)),
        (182.38104, 3.321, None),
        (-46.05734, 1.759, (1.66382, 27.35)),  # 25
        (-37.12705, 0.8, (1.6956, 59.05)),
        (317.60426, d27, None),
        (376.38055, 3.917, (1.8707, 40.73)),
        (-58.5774, 0.81, (1.66382, 27.35)),
        (2189.94018, d30, None),  # 30
        (INF, 1.356, None),  # 31: stop
        (126.95242, 3.071, (1.89286, 20.36)),
        (-202.19149, 0.12, None),
        (48.07484, 8.169, (1.497, 81.54)),
        (-51.98437, 0.8, (1.83557, 31.48)),  # 35
        (115.51448, d36, None),
        (133.6773, 9.857, (1.88123, 27.78)),
        (-94.36325, 3.311, None),
        (43.08483, 1.0, (1.83627, 32.48)),
        (24.85515, 13.411, (1.437, 95.1)),  # 40
        (-58.41518, 0.163, None),
        (-92.61025, 9.194, (1.5927, 35.31)),
        (-25.25558, 1.0, (2.0509, 26.94)),
        (74.44563, 0.478, None),
        (53.19547, 12.206, (1.48749, 70.24)),  # 45
        (-29.27809, 1.148, None),
        (-62.10509, 1.0, (1.7847, 26.29)),
        (-137.38171, 2.0, None),
        (INF, 3.62, (1.5168, 64.2)),
        (INF, 37.221, None),  # 50
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd):
    lens = Optic("US11988821B2/example-15")
    lens.surfaces.add(index=0, thickness=INF)
    for i, (radius, thickness, glass) in enumerate(table, start=1):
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
    lens.surfaces.add(index=len(table) + 1)
    lens.set_aperture("EPD", epd)
    lens.fields.set_type("angle")
    lens.fields.add(y=0)
    lens.wavelengths.add(WAVELENGTH, is_primary=True)
    return lens


def paraxial_focus(lens):
    """Distance from the last surface of the table, for light parallel to the axis."""
    y, u = lens.paraxial.marginal_ray()
    return -value(y[-2]) / value(u[-2])


out = {}
for position, (focal, f_number, *spaces) in POSITIONS.items():
    table = rows(*spaces)
    lens = build(table, focal / f_number)
    out[f"f_{position}"] = value(lens.paraxial.f2())
    out[f"bf_{position}"] = paraxial_focus(lens)
print(json.dumps(out))
