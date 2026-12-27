"""US12809140B2/example-25: zoom lens, 19 elements, 50.8 to 133.95 mm, f/2.89 to 2.9. Optiland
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
    1: (50.8, 2.89, 2.6301, 16.8108, 3.0448, 30.0632),
    2: (90.89, 2.9, 22.1824, 10.3334, 8.6185, 11.4146),
    3: (133.95, 2.9, 30.8013, 3.0058, 15.7431, 2.9987),
}

ASPHERES = {  # surface: K, A3, A4, ... A20
    22: (0.0, 1.4123537e-19, -6.8270842e-06, -5.2826591e-06, 2.099451e-06, -3.2022748e-07, -2.666951e-08, 1.2509724e-08, -3.9860442e-10, -2.098193e-10, 1.5628521e-11, 1.8824395e-12, -1.9573299e-13, -9.3054413e-15, 1.2414587e-15, 2.3497784e-17, -4.048917e-18, -2.2892072e-20, 5.4161003e-21),
    23: (0.0, -9.4156916e-20, 1.6065891e-05, -2.5110974e-06, 8.9707805e-07, -1.3602624e-07, -1.3191285e-08, 5.2991669e-09, -2.6720835e-11, -1.105582e-10, 5.1327476e-12, 1.2831079e-12, -8.8625917e-14, -8.4260128e-15, 7.083358e-16, 2.9459403e-17, -2.8241517e-18, -4.2660369e-20, 4.5396743e-21),
    32: (0.0, 7.4925968e-20, -4.7601781e-04, 4.9751171e-05, 3.883484e-06, -2.9482457e-06, 4.1195455e-07, 6.6729812e-08, -1.9110438e-08, -3.8735037e-10, 3.7658257e-10, -9.6045813e-12, -3.8406504e-12, 1.9198323e-13, 1.9243611e-14, -1.3218337e-15, -3.1438944e-17, 3.276299e-18, -4.0771244e-20),
    33: (0.0, -1.2183517e-19, -5.0702215e-04, 5.1534066e-05, 3.9248222e-06, -2.2497012e-06, 1.4305376e-07, 7.8256728e-08, -9.1213169e-09, -1.8100403e-09, 2.4715472e-10, 2.5656723e-11, -3.7525767e-12, -2.1335254e-13, 3.250012e-14, 9.5390297e-16, -1.4924077e-16, -1.7688461e-18, 2.8063511e-19),
}  # fmt: skip


def rows(d5, d12, d17, d20):
    """Surfaces 1 to 35: radius, thickness, (index, Abbe number)."""
    return [
        (76.0396, 1.9575, (1.8515, 40.78)),  # 1
        (55.2588, 8.5946, (1.437, 95.1)),
        (-640.5727, 0.2615, None),
        (55.2155, 5.5915, (1.437, 95.1)),
        (177.2697, d5, None),  # 5
        (208.7464, 2.8691, (1.437, 95.1)),
        (-204.9978, 2.1364, None),
        (529.8782, 1.0268, (1.59282, 68.62)),
        (19.1668, 4.5552, (1.76182, 26.52)),
        (26.2695, 4.2561, None),  # 10
        (-51.0547, 0.7626, (1.83481, 42.74)),
        (100.6239, d12, None),
        (44.0857, 3.245, (1.92286, 18.9)),
        (5665.3433, 0.1, None),
        (70.1417, 0.955, (2.00272, 19.32)),  # 15
        (23.5971, 7.2573, (1.497, 81.61)),
        (-54.5263, d17, None),
        (-42.467, 0.9005, (1.497, 81.61)),
        (35.8591, 2.2987, (2.00069, 25.46)),
        (74.3822, d20, None),  # 20
        (INF, 1.3, None),  # 21: stop
        (23.1493, 4.9781, (1.61881, 63.85)),
        (-749.5885, 0.0998, None),
        (52.3977, 0.8427, (1.963, 24.11)),
        (18.9598, 6.5816, (1.59282, 68.62)),  # 25
        (-35.8111, 2.1529, None),
        (168.3767, 2.284, (1.95906, 17.47)),
        (-60.0013, 0.7058, (1.8515, 40.78)),
        (21.0621, 12.7096, None),
        (192.6921, 3.4206, (1.89286, 20.36)),  # 30
        (-29.1116, 1.4998, None),
        (54.2704, 1.0709, (1.85896, 22.73)),
        (16.0211, 24.6237, None),
        (INF, 2.85, (1.51633, 64.14)),
        (INF, 1.006, None),  # 35
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd):
    lens = Optic("US12809140B2/example-25")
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
