"""US12809140B2/example-18: zoom lens, 19 elements, 50.29 to 132.62 mm, f/2.89. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 21

POSITIONS = {  # focal length, F-number, d5, d12, d17, d20
    1: (50.29, 2.89, 2.8336, 13.1757, 4.2892, 34.5591),
    2: (89.98, 2.89, 26.685, 8.7537, 5.4649, 13.954),
    3: (132.62, 2.89, 36.9073, 2.9856, 10.9755, 3.9893),
}

ASPHERES = {  # surface: K, A3, A4, ... A20
    22: (0.0, -1.046188e-20, -6.3923819e-06, -9.6741365e-07, 3.4858404e-07, -4.5462534e-09, -2.035138e-08, 2.7357946e-09, 3.1480286e-10, -7.5049508e-11, -1.2281208e-12, 9.3374796e-13, -1.6724425e-14, -6.1927862e-15, 2.1689998e-16, 2.1229175e-17, -9.5085563e-19, -2.963121e-20, 1.5007209e-21),
    23: (0.0, 6.2771277e-20, 2.0143462e-05, -2.6650607e-06, 6.9990946e-07, -4.4477067e-09, -3.0268008e-08, 3.2038025e-09, 5.6804975e-10, -1.0237627e-10, -3.9626804e-12, 1.4321978e-12, -9.1164217e-15, -1.0445213e-14, 2.9305863e-16, 3.8998884e-17, -1.5774185e-18, -5.9012641e-20, 2.8420132e-21),
    32: (0.0, 2.3414365e-21, 1.8891252e-04, 1.8665767e-05, -9.0938163e-06, -1.1614746e-06, 3.7519321e-07, 3.7194221e-08, -1.1732712e-08, -6.6855933e-10, 2.3835705e-10, 7.0045031e-12, -3.0507332e-12, -4.3373486e-14, 2.4034133e-14, 1.5490882e-16, -1.076398e-16, -2.6638477e-19, 2.1130842e-19),
    33: (0.0, 3.0458794e-20, 2.190454e-04, 2.2676218e-05, -9.9379689e-06, -1.1677591e-06, 3.9653743e-07, 3.4964417e-08, -1.1744927e-08, -6.5944712e-10, 2.351229e-10, 7.9012572e-12, -3.0679892e-12, -5.8290704e-14, 2.4943533e-14, 2.3994843e-16, -1.1422189e-16, -4.194425e-19, 2.2350639e-19),
}  # fmt: skip


def rows(d5, d12, d17, d20):
    """Surfaces 1 to 35: radius, thickness, (index, Abbe number)."""
    return [
        (91.6957, 1.9555, (1.90366, 31.34)),  # 1
        (64.2076, 7.2945, (1.437, 95.1)),
        (-1088.5197, 0.2615, None),
        (60.1849, 5.9368, (1.437, 95.1)),
        (374.9938, d5, None),  # 5
        (2347.2205, 2.3572, (1.437, 95.1)),
        (-141.1219, 2.9789, None),
        (1055.0108, 1.0217, (1.59282, 68.62)),
        (18.4933, 2.6811, (1.85896, 22.73)),
        (25.575, 4.4531, None),  # 10
        (-47.4638, 0.7569, (1.755, 52.32)),
        (104.5048, d12, None),
        (95.2305, 2.6297, (1.95906, 17.47)),
        (-165.4545, 0.1, None),
        (61.2213, 0.9579, (1.95906, 17.47)),  # 15
        (24.8625, 6.4347, (1.58913, 61.13)),
        (-78.3839, d17, None),
        (-54.4183, 0.8974, (1.53172, 48.84)),
        (27.4942, 2.5839, (2.0033, 28.27)),
        (51.2504, d20, None),  # 20
        (INF, 1.3, None),  # 21: stop
        (20.9994, 5.6178, (1.4971, 81.56)),
        (-116.2899, 0.0998, None),
        (37.6131, 0.8576, (1.91082, 35.25)),
        (15.5016, 7.0261, (1.59282, 68.62)),  # 25
        (-57.3246, 2.4998, None),
        (344.2464, 2.194, (1.64769, 33.79)),
        (-46.0967, 0.6626, (1.691, 54.82)),
        (19.9368, 10.1869, None),
        (31.355, 5.0367, (1.62004, 36.26)),  # 30
        (-28.9296, 0.0999, None),
        (-68.266, 1.074, (1.6935, 53.18)),
        (22.3346, 26.9151, None),
        (INF, 2.85, (1.51633, 64.14)),
        (INF, 1.0038, None),  # 35
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd):
    lens = Optic("US12809140B2/example-18")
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
    table = rows(*spaces)
    lens = build(table, focal / f_number)
    out[f"f_{position}"] = value(lens.paraxial.f2())
    # From surface 33, the last one with power, with the plates as thickness / index.
    out[f"bf_{position}"] = paraxial_focus(lens) + (
        sum(t / (glass[0] if glass else 1) for _, t, glass in table[32:-1])
    )
print(json.dumps(out))
