"""US7443603B2/table-1: zoom lens, 19 elements, 12.35 to 27.2 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1  # not given in the patent

POSITIONS = {  # focal length, F-number, d11, d16, d22, d31; F/4 is assumed, no result depends on it
    1: (12.35, 4.0, 22.74, 2.92, 16.61, 39.106101),
    2: (18.0, 4.0, 11.23, 8.49, 11.04, 45.236983),
    3: (27.2, 4.0, 3.73, 15.71, 3.82, 56.217028),
}

ASPHERES = {  # surface: K, A4, A6
    6: (0.0, -4.2793e-05, -6.3602e-09),
    7: (0.0, 4.5876e-06, 6.3267e-08),
    29: (0.0, -2.0106e-05, -2.2331e-09),
}  # fmt: skip


def rows(d11, d16, d22, d31):
    """Surfaces 1 to 31: radius, thickness, (index, Abbe number)."""
    return [
        (858.206, 2.45, (1.7859, 44.2)),  # 1: stop
        (-858.206, 0.2, None),
        (75.826, 2.0, (1.804, 46.6)),
        (18.361, 6.2, None),
        (36.116, 2.2, (1.52538, 56.3)),  # 5
        (17.815, 10.9, None),
        (179.763, 0.2, (1.52972, 42.7)),
        (94.285, 1.4, (1.804, 46.6)),
        (21.748, 0.67, None),
        (23.242, 4.79, (1.6727, 32.1)),  # 10
        (125.165, d11, None),
        (80.962, 1.2, (1.80518, 25.4)),
        (16.554, 4.04, (1.59551, 39.2)),
        (-81.31, 1.63, None),
        (27.064, 3.48, (1.56732, 42.8)),  # 15
        (-52.067, d16, None),
        (-1135.057, 1.78, (1.51633, 64.1)),
        (-34.252, 1.1, (1.804, 46.6)),
        (73.268, 1.03, None),
        (-40.185, 1.1, (1.8044, 39.6)),  # 20
        (19.677, 4.13, (1.84666, 23.8)),
        (-81.952, d22, None),
        (35.503, 5.98, (1.497, 81.6)),
        (-16.308, 1.2, (1.804, 46.6)),
        (-21.919, 0.1, None),  # 25
        (-948.014, 4.68, (1.497, 81.6)),
        (-18.857, 1.0, (1.8061, 33.3)),
        (114.003, 0.67, None),
        (407.185, 0.1, (1.52972, 42.7)),
        (407.185, 3.7, (1.48749, 70.2)),  # 30
        (-27.3, d31, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd):
    lens = Optic("US7443603B2/table-1")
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
