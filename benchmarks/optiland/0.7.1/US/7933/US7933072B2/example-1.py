"""US7933072B2/example-1: zoom lens, 12 elements, 36.25 to 87.01 mm, f/4.1 to 6.2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 13

POSITIONS = {  # focal length, F-number, d6, d8, d13, d22
    1: (36.25, 4.1, 10.38, 51.04, 9.19, 60.2),
    2: (65.26, 5, 14.49, 12.12, 3.72, 91.71),
    3: (87.01, 6.2, 10.13, 1.6, 2.63, 113.7),
}

ASPHERES = {  # surface: conic constant, A3, A4, A5, A6, A7, A8, A9, A10, A11, A12, A13, A14, A15, A16, A17, A18, A19, A20
    4: (-1.000202, -7.8941048e-06, 3.4238341e-06, -1.0680428e-06, 7.9338412e-08, -2.3939406e-09, 2.4379184e-12, -2.6013593e-13, 2.8743648e-14, 2.105391e-15, 6.5510324e-17, -3.5588453e-21, -6.8550615e-19, 4.5405327e-21, 9.8592767e-22, 2.5138858e-23, -3.2548866e-24, 7.8715345e-26, -6.0628925e-28),
}  # fmt: skip


def rows(d6, d8, d13, d22):
    """Surfaces 1 to 22: radius, thickness, (index, Abbe number)."""
    return [
        (127.609, 3.5, (1.72916, 54.7)),  # 1
        (31.787, 15.45, None),
        (INF, 2.04, (1.5176, 63.5)),
        (35.019, 7.68, None),
        (67.431, 9.9, (1.883, 40.8)),  # 5
        (-163.829, d6, None),
        (-100.05, 1.66, (1.6968, 55.5)),
        (INF, d8, None),
        (36.035, 11.3, (1.48749, 70.2)),
        (-41.022, 1.39, (1.834, 37.3)),  # 10
        (44.105, 9.13, (1.71736, 29.5)),
        (-149.464, 1.98, None),
        (INF, d13, None),  # 13: stop
        (53.604, 3.95, (1.48749, 70.2)),
        (-144.409, 0.16, None),  # 15
        (30.802, 2.39, (1.883, 40.8)),
        (20.34, 1.12, None),
        (20.444, 16.42, (1.497, 81.6)),
        (-34.548, 1.0, (1.788, 47.4)),
        (34.548, 1.88, None),  # 20
        (-311.842, 2.0, (1.90366, 31.3)),
        (-60.125, d22, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd):
    lens = Optic("US7933072B2/example-1")
    lens.surfaces.add(index=0, thickness=INF)
    for i, (radius, thickness, glass) in enumerate(table, start=1):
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
    lens = build(rows(*spaces), focal / f_number)
    out[f"f_{position}"] = value(lens.paraxial.f2())
    out[f"bf_{position}"] = paraxial_focus(lens)
print(json.dumps(out))
