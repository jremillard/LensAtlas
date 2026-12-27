"""US12809140B2/example-20: zoom lens, 19 elements, 50.67 to 133.6 mm, f/2.89. Optiland 0.7.1.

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
    1: (50.67, 2.89, 2.1821, 14.9282, 4.0328, 34.7519),
    2: (90.65, 2.89, 28.2119, 9.757, 5.0116, 12.9144),
    3: (133.6, 2.89, 39.6839, 2.98, 9.2353, 3.9958),
}

ASPHERES = {  # surface: K, A3, A4, ... A20
    22: (0.0, 1.046188e-20, -6.8175312e-06, -7.971936e-07, 2.5777556e-07, 8.5037259e-09, -1.8630043e-08, 2.1875259e-09, 3.1314037e-10, -6.5659723e-11, -1.5019723e-12, 8.4068602e-13, -1.2855058e-14, -5.6370473e-15, 1.913032e-16, 1.9383388e-17, -8.6489473e-19, -2.7017375e-20, 1.3799228e-21),
    23: (0.0, 0.0, 2.2758731e-05, -1.5170455e-06, 3.664299e-07, 1.3301461e-08, -2.2867582e-08, 2.3816459e-09, 4.6813719e-10, -8.8892018e-11, -2.9621115e-12, 1.3074225e-12, -1.6944446e-14, -9.7659258e-15, 3.3805429e-16, 3.6961877e-17, -1.7382134e-18, -5.6406256e-20, 3.0953067e-21),
    32: (0.0, -2.3414365e-21, 1.4623895e-04, 1.1084876e-05, -6.0202525e-06, -8.0583141e-07, 2.2747527e-07, 2.7816156e-08, -7.3109577e-09, -5.096426e-10, 1.5186137e-10, 5.1361341e-12, -1.9278486e-12, -2.8313651e-14, 1.4692878e-14, 8.1497393e-17, -6.2802099e-17, -1.0825133e-19, 1.175484e-19),
    33: (0.0, -1.5229397e-20, 1.7331639e-04, 1.7825753e-05, -7.5378131e-06, -8.0351102e-07, 2.6856593e-07, 2.3906538e-08, -7.5130144e-09, -4.8836625e-10, 1.4890521e-10, 6.463665e-12, -1.9513012e-12, -5.1938068e-14, 1.5867895e-14, 2.2763823e-16, -7.1984495e-17, -4.1526186e-19, 1.3826886e-19),
}  # fmt: skip


def rows(d5, d12, d17, d20):
    """Surfaces 1 to 35: radius, thickness, (index, Abbe number)."""
    return [
        (94.3082, 1.953, (1.90525, 35.04)),  # 1
        (62.9352, 7.0389, (1.437, 95.1)),
        (6417.6747, 0.2615, None),
        (60.4175, 6.245, (1.437, 95.1)),
        (616.2513, d5, None),  # 5
        (266.2525, 2.747, (1.437, 95.1)),
        (-156.5361, 3.1286, None),
        (2552.1355, 1.0201, (1.59282, 68.62)),
        (19.1412, 2.3293, (1.89286, 20.36)),
        (24.7393, 4.8845, None),  # 10
        (-39.5141, 0.7552, (1.72916, 54.68)),
        (309.8171, d12, None),
        (138.3796, 2.4208, (1.95906, 17.47)),
        (-139.5193, 0.1, None),
        (62.2412, 0.9533, (1.95906, 17.47)),  # 15
        (26.0946, 6.5983, (1.552, 70.7)),
        (-59.4537, d17, None),
        (-56.1172, 0.8964, (1.53996, 59.46)),
        (26.9865, 2.794, (1.95375, 32.32)),
        (56.1491, d20, None),  # 20
        (INF, 1.3, None),  # 21: stop
        (20.9994, 5.5351, (1.4971, 81.56)),
        (-112.2811, 0.1824, None),
        (34.4622, 0.8627, (1.91082, 35.25)),
        (15.3933, 7.492, (1.59282, 68.62)),  # 25
        (-46.9358, 2.5, None),
        (-2450.7971, 1.7947, (1.85896, 22.73)),
        (-60.0013, 0.6632, (1.7725, 49.6)),
        (18.4553, 9.5659, None),
        (33.5255, 5.1205, (1.59551, 39.24)),  # 30
        (-26.3839, 0.0998, None),
        (-106.7695, 1.071, (1.72903, 54.04)),
        (20.3936, 25.6307, None),
        (INF, 2.85, (1.51633, 64.14)),
        (INF, 1.0024, None),  # 35
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd):
    lens = Optic("US12809140B2/example-20")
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
