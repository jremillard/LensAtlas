"""US10175464B2/embodiment-5: zoom lens, 10 elements, 15.35 to 44.16 mm, f/3.58 to 6.44. Optiland
0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 12

POSITIONS = {  # focal length, F-number, d6, d14, d16, d18
    1: (15.35, 3.58, 24.82, 1.5, 6.86, 3.86),
    2: (30.0, 5.01, 6.86, 2.69, 5.68, 16.28),
    3: (44.16, 6.44, 1.0, 3.28, 5.08, 28.45),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    3: (0.0, -5.18235e-05, 2.59824e-07, -5.12267e-09, 7.28702e-11, -3.53815e-13),
    4: (0.0, -9.18491e-05, 1.75955e-07, -5.05559e-09, 6.52891e-11, -3.68547e-13),
    13: (0.0, -8.22096e-05, 8.55696e-07, 3.39182e-07, -4.95845e-09, 0.0),
    14: (0.0, 1.08887e-04, 2.76023e-06, 2.93647e-07, -3.3992e-09, 0.0),
    17: (0.0, -2.32376e-05, 1.1876e-05, -8.09522e-07, 2.07725e-08, -1.96508e-10),
    18: (0.0, 3.41849e-05, 7.53887e-06, -4.46254e-07, 9.60426e-09, -7.42587e-11),
}  # fmt: skip


def rows(d6, d14, d16, d18):
    """Surfaces 1 to 21: radius, thickness, (index, Abbe number)."""
    return [
        (32.694, 1.5, (1.804, 46.6)),  # 1
        (11.521, 8.41, None),
        (202.243, 2.0, (1.52996, 55.8)),
        (54.898, 0.21, None),
        (71.414, 1.82, (1.92286, 18.9)),  # 5
        (515.12, d6, None),
        (269.41, 1.41, (1.48749, 70.2)),
        (-52.547, 1.0, None),
        (11.681, 3.21, (1.734, 51.5)),
        (-357.954, 0.93, (1.85478, 24.8)),  # 10
        (27.781, 1.17, None),
        (INF, 2.23, None),  # 12: stop
        (-303.652, 1.57, (1.58313, 59.4)),
        (-25.134, d14, None),
        (31.792, 0.7, (2.001, 29.1)),  # 15
        (16.314, d16, None),
        (-25.252, 1.3, (1.58313, 59.4)),
        (-56.591, d18, None),
        (-81.816, 3.8, (1.62041, 60.3)),
        (-27.464, 0.2, None),  # 20
        (INF, 10.5, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd):
    lens = Optic("US10175464B2/embodiment-5")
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
    # From surface 20, the last one with power.
    out[f"bf_{position}"] = paraxial_focus(lens) + (
        sum(thickness for _, thickness, _ in table[19:-1])
    )
print(json.dumps(out))
