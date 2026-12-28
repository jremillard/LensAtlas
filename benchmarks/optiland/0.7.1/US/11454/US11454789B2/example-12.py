"""US11454789B2/example-12: zoom lens, 16 elements, 18.55 to 193.89 mm, f/3.61 to 6.5. Optiland
0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 13

POSITIONS = {  # focal length, F-number, d5, d12, d22, d25, d29
    1: (18.55, 3.61, 0.8, 24.691, 1.4841, 12.9716, 9.2073),
    2: (52.65, 4.94, 26.8714, 9.3613, 4.3651, 10.0906, 24.667),
    3: (193.89, 6.5, 59.3848, 1.5251, 1.5126, 12.9431, 44.1645),
}

ASPHERES = {  # surface: K, A3, A4, ... A10
    6: (0.0, -1.4161008e-20, -6.49401e-06, -1.0652837e-06, -1.4933325e-08, 6.6598503e-09, -4.7384081e-10, 1.0214831e-12, 6.3765687e-13),
    7: (0.0, 1.2548636e-20, 8.4300564e-06, -3.066298e-06, 1.5937038e-07, 1.5165621e-08, -2.2655129e-09, -8.4859424e-11, 7.2264061e-12),
    11: (0.0, 0.0, 1.1681124e-04, -1.6533226e-05, -5.3845256e-07, 3.3178142e-07, -1.1683093e-08, -1.7366625e-09, 1.0225811e-10),
    12: (0.0, 0.0, 7.0490459e-05, -1.4755292e-05, -6.8286991e-07, 2.9582757e-07, -7.6713103e-09, -1.7979985e-09, 8.6270995e-11),
    14: (0.0, 2.1684043e-20, -2.7243889e-05, 5.3717033e-06, -8.8131847e-07, -2.7217741e-10, 1.3061377e-08, -4.7791556e-10, -1.2779591e-10),
    15: (0.0, -2.1684043e-20, 3.1467394e-05, 3.4717752e-06, -1.0768853e-07, -9.2499298e-09, 5.8281444e-09, -3.9269618e-10, -7.5965835e-11),
    21: (0.0, -2.7755576e-18, -4.0700743e-05, -2.2341707e-05, 1.012381e-05, -2.5211741e-06, 3.7391437e-07, -3.1573553e-08, 1.086942e-09),
    22: (0.0, -2.7755576e-18, 4.1669659e-05, -1.7335922e-05, 7.0062165e-06, -1.7115968e-06, 2.5821694e-07, -2.2519475e-08, 7.9545426e-10),
}  # fmt: skip


def rows(d5, d12, d22, d25, d29):
    """Surfaces 1 to 37: radius, thickness, (index, Abbe number)."""
    return [
        (75.91612, 1.7, (1.72825, 28.46)),  # 1
        (50.43929, 7.51, (1.497, 81.61)),
        (498.17395, 0.15, None),
        (73.03592, 4.097, (1.618, 63.33)),
        (236.61525, d5, None),  # 5
        (34.57249, 1.6, (1.854, 40.38)),
        (10.95979, 6.664, None),
        (-75.41639, 0.7, (1.83481, 42.72)),
        (49.50782, 4.95, (1.80809, 22.76)),
        (-21.93133, 0.494, None),  # 10
        (-17.80035, 0.7, (1.854, 40.38)),
        (-89.7236, d12, None),
        (INF, 0.8, None),  # 13: stop
        (16.82053, 4.64, (1.58313, 59.38)),
        (-97.43388, 0.562, None),  # 15
        (36.44236, 4.742, (1.48749, 70.24)),
        (-16.27287, 0.15, None),
        (-24.16756, 0.6, (1.762, 40.1)),
        (11.88271, 3.01, (1.497, 81.54)),
        (24.06356, 2.0, None),  # 20
        (16.49882, 5.056, (1.4971, 81.56)),
        (-21.60603, d22, None),
        (153.73002, 2.015, (1.85026, 32.27)),
        (-45.77562, 0.61, (1.618, 63.33)),
        (15.16827, d25, None),  # 25
        (-38.58338, 1.0, (1.65412, 39.68)),
        (-390.04981, 0.196, None),
        (29.84549, 3.672, (1.53996, 59.46)),
        (137.76812, d29, None),
        (INF, 0.6, (1.54763, 54.99)),  # 30
        (INF, 0.81, None),
        (INF, 0.35, (1.54763, 54.99)),
        (INF, 0.6, (1.54763, 54.99)),
        (INF, 0.6, (1.54763, 54.99)),
        (INF, 0.5, None),  # 35
        (INF, 0.7, (1.49784, 54.95)),
        (INF, 1.1, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd):
    lens = Optic("US11454789B2/example-12")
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
    # From surface 29, the last one with power, with the plates as thickness / index.
    out[f"bf_{position}"] = paraxial_focus(lens) + (
        sum(t / (glass[0] if glass else 1) for _, t, glass in table[28:-1])
    )
print(json.dumps(out))
