"""US11668914B2/example-1: zoom lens, 27 elements, 72.45 to 193.291 mm, f/2.86 to 2.93. Optiland
0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 21

POSITIONS = {  # focal length, F-number, half field, d6, d16, d18, d35, d39, d41, d47
    1: (72.4503, 2.85653, 16.853, 1.0, 44.0729, 1.0, 2.4, 22.5695, 7.9035, 1.105433),
    2: (120.0005, 2.91267, None, 21.9842, 20.6237, 3.465, 5.5734, 21.2927, 6.0068, 1.089611),
    3: (193.2912, 2.92713, None, 40.3077, 1.0, 4.7651, 3.444, 26.0456, 3.3833, 1.059866),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    30: (10.0141, -3.83964e-06, -9.27978e-09, 9.80778e-11, -3.00132e-13, 3.69143e-16, 8.53756e-19),
    31: (-1.56601, 2.33763e-06, -4.63015e-09, 5.44291e-11, 9.02742e-15, -6.659e-16, 2.2792e-18),
}  # fmt: skip


def rows(d6, d16, d18, d35, d39, d41, d47):
    """Surfaces 1 to 47: radius, thickness, (index, Abbe number)."""
    return [
        (113.8864, 2.4, (1.90366, 31.3)),  # 1
        (73.343, 1.4, None),
        (73.2697, 10.9387, (1.437, 95.1)),
        (-1099.6098, 0.2, None),
        (73.0121, 9.0624, (1.437, 95.1)),  # 5
        (1427.7847, d6, None),
        (325.2386, 3.8173, (1.7552, 27.5)),
        (-237.6458, 0.2, None),
        (1883.8525, 1.5, (1.70154, 41.1)),
        (36.6259, 9.3504, None),  # 10
        (-106.8087, 1.5, (1.497, 81.6)),
        (41.5501, 0.01, (1.56732, 42.8)),
        (41.5501, 6.1903, (1.90366, 31.3)),
        (-2919.0945, 4.3472, None),
        (-47.2941, 1.5, (1.62299, 58.1)),  # 15
        (1090.4665, d16, None),
        (72.8984, 6.2043, (1.834, 37.3)),
        (-125.9193, d18, None),
        (54.1597, 3.5, (1.497, 81.6)),
        (129.1863, 2.7, None),  # 20
        (INF, 3.0, None),  # 21: stop
        (-306.6843, 4.4656, (1.437, 95.1)),
        (-41.6596, 0.01, (1.56732, 42.8)),
        (-41.6596, 1.2, (1.84666, 23.8)),
        (50.7424, 2.4, None),  # 25
        (38.5161, 1.5, (1.84666, 23.8)),
        (29.5561, 0.01, (1.56732, 42.8)),
        (29.5561, 6.0, (1.497, 81.6)),
        (446.8342, 0.3, None),
        (85.8436, 5.4, (1.58699, 59.5)),  # 30
        (-66.5674, 3.0, None),
        (-55.0039, 1.4, (1.58144, 40.9)),
        (-317.6263, 0.01, (1.56732, 42.8)),
        (-317.6263, 3.7, (1.84666, 23.8)),
        (-47.9926, d35, None),  # 35
        (-3242.457, 3.3034, (1.86966, 20)),
        (-45.6851, 0.01, (1.56732, 42.8)),
        (-45.6851, 0.7, (1.70154, 41.1)),
        (37.6684, d39, None),
        (328.8951, 4.2171, (1.72825, 28.3)),  # 40
        (-62.1032, d41, None),
        (-44.1059, 1.4, (1.84666, 23.8)),
        (238.3554, 0.2, None),
        (47.9979, 4.8174, (1.65844, 50.9)),
        (198.7161, 31.0, None),  # 45
        (INF, 2.1, (1.5168, 64.2)),
        (INF, d47, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US11668914B2/example-1")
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
    lens.fields.add(y=angle)
    lens.wavelengths.add(WAVELENGTH, is_primary=True)
    return lens


def paraxial_focus(lens):
    """Distance from the last surface of the table, for light parallel to the axis."""
    y, u = lens.paraxial.marginal_ray()
    return -value(y[-2]) / value(u[-2])


def chief_ray_height(lens):
    lens.ray_tracer.set_aiming("robust")
    try:
        return abs(value(lens.trace_generic(0, 1, 0, 0, WAVELENGTH).y))
    except ValueError:  # no chief ray found
        return np.nan


out = {}
for position, (focal, f_number, angle, *spaces) in POSITIONS.items():
    table = rows(*spaces)
    lens = build(table, focal / f_number, angle or 0.0)
    out[f"f_{position}"] = value(lens.paraxial.f2())
    out[f"bf_{position}"] = paraxial_focus(lens)
    if angle:
        out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))
