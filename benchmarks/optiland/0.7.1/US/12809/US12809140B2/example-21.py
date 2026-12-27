"""US12809140B2/example-21: zoom lens, 20 elements, 50.63 to 133.52 mm, f/2.88 to 2.89. Optiland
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

POSITIONS = {  # focal length, F-number, d5, d12, d17, d20
    1: (50.63, 2.88, 1.9312, 18.6801, 4.3124, 26.6097),
    2: (90.59, 2.89, 27.0737, 12.4174, 4.0862, 7.9562),
    3: (133.52, 2.89, 39.0453, 2.9713, 5.5029, 4.0138),
}

ASPHERES = {  # surface: K, A3, A4, ... A20
    22: (0.0, 1.046188e-20, -1.6355264e-05, 3.5924758e-06, -1.2802104e-06, 1.5702692e-07, 1.4372541e-08, -5.6346297e-09, 1.3355799e-10, 8.938702e-11, -5.6326438e-12, -8.3569439e-13, 7.1315234e-14, 4.7185491e-15, -4.7182758e-16, -1.5045136e-17, 1.6497073e-18, 2.0892303e-20, -2.4225872e-21),
    23: (0.0, -8.3695036e-20, 1.0679141e-05, -7.2080315e-06, 2.0763511e-06, -1.0568281e-07, -6.1269225e-08, 8.4829105e-09, 7.8592262e-10, -1.8917843e-10, -2.9304893e-12, 2.138023e-12, -3.3404243e-14, -1.3449425e-14, 4.3005011e-16, 4.5237652e-17, -1.8925378e-18, -6.3849222e-20, 3.0794596e-21),
    34: (0.0, -3.7462984e-20, 5.9157101e-04, 3.8237457e-05, -2.230632e-05, 2.5184431e-07, 5.9795189e-07, -4.8896321e-08, -1.0105034e-08, 1.5131733e-09, 8.7455087e-11, -2.3952494e-11, -4.6182435e-14, 2.128226e-13, -5.9973832e-15, -1.0038515e-15, 4.7683331e-17, 1.9514271e-18, -1.1988799e-19),
    35: (0.0, 2.1321155e-19, 5.8170552e-04, 5.9111845e-05, -2.824926e-05, 1.1729706e-06, 6.5292706e-07, -9.288343e-08, -6.0404677e-09, 2.1194259e-09, -3.3581054e-11, -2.538531e-11, 1.4049808e-12, 1.734089e-13, -1.479419e-14, -6.4304097e-16, 7.4329344e-17, 1.0093186e-18, -1.5356526e-19),
}  # fmt: skip


def rows(d5, d12, d17, d20):
    """Surfaces 1 to 37: radius, thickness, (index, Abbe number)."""
    return [
        (115.4774, 1.9599, (1.91082, 35.25)),  # 1
        (73.9315, 7.8128, (1.437, 95.1)),
        (-287.715, 0.2615, None),
        (67.6182, 5.751, (1.437, 95.1)),
        (781.3473, d5, None),  # 5
        (209.1069, 3.4305, (1.437, 95.1)),
        (-115.1173, 2.7084, None),
        (1580.4117, 1.0238, (1.59282, 68.62)),
        (20.9514, 2.0829, (1.89286, 20.36)),
        (26.5077, 5.002, None),  # 10
        (-33.5574, 0.7617, (1.755, 52.32)),
        (-1630.9951, d12, None),
        (419.1666, 2.7644, (1.883, 39.22)),
        (-64.8143, 0.1, None),
        (40.6769, 0.9587, (1.95906, 17.47)),  # 15
        (17.7928, 5.8978, (1.76385, 48.49)),
        (57.0789, d17, None),
        (-196.2989, 0.9009, (1.744, 44.79)),
        (22.9567, 3.9084, (1.95906, 17.47)),
        (80.0805, d20, None),  # 20
        (INF, 1.3, None),  # 21: stop
        (19.1551, 6.7866, (1.4971, 81.56)),
        (-410.3545, 0.0998, None),
        (199.8956, 2.0, (1.95906, 17.47)),
        (904.4046, 0.1, None),  # 25
        (31.0117, 0.8502, (1.8061, 40.93)),
        (12.6534, 4.4696, (1.55032, 75.5)),
        (20.0, 14.5914, None),
        (-321.0258, 3.0, (1.59282, 68.62)),
        (-29.2585, 1.0, (1.95906, 17.47)),  # 30
        (-48.7282, 0.1, None),
        (26.2236, 3.0, (1.7495, 35.33)),
        (58.4042, 2.4965, None),
        (-38.8146, 1.0759, (1.4971, 81.56)),
        (122.6994, 30.4503, None),  # 35
        (INF, 2.85, (1.51633, 64.14)),
        (INF, 1.0068, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd):
    lens = Optic("US12809140B2/example-21")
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
    # From surface 35, the last one with power, with the plates as thickness / index.
    out[f"bf_{position}"] = paraxial_focus(lens) + (
        sum(t / (glass[0] if glass else 1) for _, t, glass in table[34:-1])
    )
print(json.dumps(out))
