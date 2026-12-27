"""US11899190B2/example-3: zoom lens, 11 elements, 18.725 to 52.826 mm, f/3.59 to 5.95. Optiland
0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 10

POSITIONS = {  # focal length, F-number, half field, d2, d9, d17, d19
    1: (18.7252, 3.59121, 49.5276, 0.5, 21.3171, 6.1698, 5.5),
    2: (31.4517, 4.59215, None, 8.6531, 8.3279, 8.8509, 14.7009),
    3: (52.8261, 5.94699, None, 30.9673, 2.4958, 8.5415, 31.3777),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    11: (0.0, 3.18014e-06, -7.23233e-08, -5.81701e-10, 1.23499e-12, -1.4072e-13, 0.0),
    12: (0.0, 3.46601e-05, -3.47479e-08, -3.40482e-10, -1.62899e-11, 0.0, 0.0),
    18: (0.0, 8.82062e-05, 8.52602e-09, -7.77333e-09, 4.03562e-11, 2.41659e-12, -2.15259e-14),
    19: (0.0, 1.0227e-04, -4.92649e-07, 3.36192e-09, -1.03646e-10, 2.27915e-12, -1.34418e-14),
}  # fmt: skip


def rows(d2, d9, d17, d19):
    """Surfaces 1 to 21: radius, thickness, (index, Abbe number)."""
    return [
        (103.7644, 4.4744, (1.59283, 68.6)),  # 1
        (1198.1905, d2, None),
        (62.4265, 1.1, (2.001, 29.1)),
        (14.3267, 8.6107, None),
        (-54.9883, 3.5613, (1.59283, 68.6)),  # 5
        (17.8691, 8.6924, (1.85883, 30)),
        (-178.4818, 0.1524, None),
        (-177.0796, 0.8, (1.834, 37.3)),
        (696.315, d9, None),
        (INF, 1.4, None),  # 10: stop
        (19.9633, 3.456, (1.80998, 40.9)),
        (56.3623, 3.1835, None),
        (29.5818, 3.653, (1.497, 81.6)),
        (-29.5818, 2.0803, None),
        (INF, 0.6, (1.8061, 33.3)),  # 15
        (10.0729, 4.7474, (1.497, 81.6)),
        (-38.6209, d17, None),
        (-38.7438, 1.5, (1.58313, 59.5)),
        (189.2584, d19, None),
        (-38.9401, 2.7514, (2.00272, 19.3)),  # 20
        (-30.2676, 20.0003, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US11899190B2/example-3")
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
