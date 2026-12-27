"""US10641986B2/example-1: zoom lens, 23 elements, 20.45 to 118.42 mm, f/3.32. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 26

POSITIONS = {  # focal length, F-number, d15, d22, d25
    1: (20.45, 3.32, 1.54, 47.88, 14.71),
    2: (59.31, 3.32, 42.02, 7.36, 14.75),
    3: (118.42, 3.32, 57.17, 5.49, 1.47),
}

ASPHERES = {  # surface: K, A3, A4, ... A20
    16: (0.0, -1.4481371e-20, -2.2097151e-06, 1.1906712e-06, -2.1344004e-07, 1.2774506e-08, 1.1294113e-09, -2.328634e-10, 1.4115083e-11, 4.6903088e-13, -1.7545649e-13, 9.6716937e-15, 6.5945061e-16, -7.7270143e-17, -2.4667346e-19, 2.3248734e-19, -4.1986679e-21, -2.5896844e-22, 7.5912487e-24),
}  # fmt: skip


def rows(d15, d22, d25):
    """Surfaces 1 to 43: radius, thickness, (index, Abbe number)."""
    return [
        (370.38276, 2.53, (1.772499, 49.6)),  # 1
        (57.75739, 26.80621, None),
        (-152.87368, 2.2, (1.695602, 59.05)),
        (486.7334, 0.39, None),
        (103.42182, 4.56107, (1.89286, 20.36)),  # 5
        (194.06007, 6.98917, None),
        (INF, 6.83489, (1.43875, 94.66)),
        (-128.10202, 0.12, None),
        (371.48362, 5.66802, (1.43875, 94.66)),
        (-249.30474, 9.12857, None),  # 10
        (93.94676, 2.19983, (1.84666, 23.88)),
        (56.39558, 16.02634, (1.43875, 94.66)),
        (-130.65476, 0.12, None),
        (72.96983, 5.84576, (1.695602, 59.05)),
        (264.75541, d15, None),  # 15
        (47.39581, 1.38, (1.854, 40.38)),
        (23.6414, 7.04442, None),
        (-51.14856, 1.0491, (1.63246, 63.77)),
        (38.48116, 5.84592, None),
        (44.54062, 5.58518, (1.592701, 35.31)),  # 20
        (-55.99669, 1.05, (1.592824, 68.62)),
        (-270.02836, d22, None),
        (-39.56418, 1.05, (1.63246, 63.77)),
        (44.13413, 4.04616, (1.625882, 35.7)),
        (-177.97071, d25, None),  # 25
        (INF, 1.52068, None),  # 26: stop
        (134.91398, 3.33963, (1.9165, 31.6)),
        (-85.19407, 0.20018, None),
        (30.9016, 8.07631, (1.496999, 81.54)),
        (-41.69367, 1.89903, (1.910823, 35.25)),  # 30
        (85.64653, 5.3375, None),
        (36.30103, 6.58324, (1.749497, 35.28)),
        (-105.5086, 0.9991, None),
        (138.71124, 1.1, (1.900433, 37.37)),
        (18.11707, 9.50941, (1.63246, 63.77)),  # 35
        (-111.49284, 0.1191, None),
        (39.11125, 8.33426, (1.43875, 94.66)),
        (-24.02071, 2.0009, (1.953748, 32.32)),
        (27.28562, 18.99884, None),
        (48.65552, 4.69458, (1.720467, 34.71)),  # 40
        (-182.07198, 0.0, None),
        (INF, 2.3, (1.51633, 64.14)),
        (INF, 34.0425, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd):
    lens = Optic("US10641986B2/example-1")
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
    # From surface 41, the last one with power, with the plates as thickness / index.
    out[f"bf_{position}"] = paraxial_focus(lens) + (
        sum(t / (glass[0] if glass else 1) for _, t, glass in table[40:-1])
    )
print(json.dumps(out))
