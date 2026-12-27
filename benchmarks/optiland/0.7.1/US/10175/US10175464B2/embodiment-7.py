"""US10175464B2/embodiment-7: zoom lens, 10 elements, 18.19 to 52.33 mm, f/3.65 to 5.8. Optiland
0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 15

POSITIONS = {  # focal length, F-number, d6, d15, d17, d19, d21
    1: (18.19, 3.65, 23.84, 1.5, 9.2, 0.53, 1.45),
    2: (22.74, 3.91, 17.11, 2.43, 8.27, 5.26, 0.2),
    3: (52.33, 5.8, 1.0, 5.99, 4.71, 27.09, 0.2),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    3: (0.0, -1.65767e-04, 4.89815e-07, 3.7871e-10, -5.33269e-12, -6.49289e-14),
    4: (0.0, -2.28363e-04, 7.31642e-07, -1.35248e-09, -1.49118e-11, 1.04398e-14),
    9: (0.0, -1.06339e-05, -2.08809e-07, 1.49869e-09, 1.13919e-11, 0.0),
    10: (0.0, 7.40426e-05, -5.24509e-07, 8.33767e-09, -4.77832e-11, 0.0),
    18: (0.0, -5.69265e-05, 4.13028e-06, -1.08753e-07, 1.62089e-09, -8.34383e-12),
    19: (0.0, -2.79677e-05, 2.59056e-06, -5.81221e-08, 7.66071e-10, -3.22649e-12),
}  # fmt: skip


def rows(d6, d15, d17, d19, d21):
    """Surfaces 1 to 22: radius, thickness, (index, Abbe number)."""
    return [
        (108.067, 0.8, (1.816, 46.6)),  # 1
        (13.74, 4.01, None),
        (25.767, 2.5, (1.52996, 55.8)),
        (18.578, 0.46, None),
        (39.925, 2.3, (1.85478, 24.8)),  # 5
        (355.429, d6, None),
        (132.954, 1.43, (1.48749, 70.2)),
        (-73.984, 2.0, None),
        (10.751, 3.64, (1.854, 40.4)),
        (117.358, 0.51, None),  # 10
        (39.099, 0.8, (2.001, 29.1)),
        (8.711, 0.73, None),
        (11.584, 4.29, (1.497, 81.5)),
        (-22.597, 0.2, None),
        (INF, d15, None),  # 15: stop
        (55.694, 0.8, (1.72916, 54.7)),
        (12.387, d17, None),
        (-92.05, 1.2, (1.854, 40.4)),
        (-432.428, d19, None),
        (-306.289, 4.01, (1.741, 52.6)),  # 20
        (-31.259, d21, None),
        (INF, 13.8, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd):
    lens = Optic("US10175464B2/embodiment-7")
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
    # From surface 21, the last one with power.
    out[f"bf_{position}"] = paraxial_focus(lens) + (
        sum(thickness for _, thickness, _ in table[20:-1])
    )
print(json.dumps(out))
