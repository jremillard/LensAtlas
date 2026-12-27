"""US11966030B2/example-8: zoom lens, 15 elements, 20.618 to 31.133 mm, f/4.12. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 12

POSITIONS = {  # focal length, F-number, d7, d18, d23, d25
    1: (20.618, 4.12, 12.883, 1.22, 4.358, 1.0),
    2: (26.803, 4.12, 4.671, 2.676, 2.208, 10.043),
    3: (31.133, 4.12, 0.996, 3.467, 0.88, 16.214),
}

ASPHERES = {  # surface: K, A4, A5, ... A10
    3: (0.0, 3.587044e-05, -2.3734946e-06, -3.6226413e-08, 6.4859358e-09, 9.6608518e-11, -1.7375638e-11, 3.5815091e-13),
    4: (0.0, 2.3281112e-05, -2.559986e-06, -2.0630576e-08, 1.7665547e-09, -1.1523211e-10, 3.0890582e-11, -1.4729026e-12),
    10: (0.0, 2.8687032e-05, -5.3061919e-08, 2.548034e-07, 3.7326117e-09, -1.1772298e-09, -1.2046567e-12, 1.0593069e-12),
    11: (0.0, 4.6534634e-05, 6.9839493e-07, 1.6193543e-07, 9.99191e-09, 7.6898898e-11, -1.412734e-10, 7.0569659e-12),
    17: (0.0, -1.2766474e-05, 2.7327401e-07, -1.0700992e-07, 8.5030244e-09, 1.0966673e-10, -6.6128529e-11, 2.8035224e-12),
    18: (0.0, 7.4543629e-07, -2.1540238e-07, 4.8985509e-09, 5.9851384e-10, -8.7746543e-12, -1.5763851e-11, 8.2341267e-13),
    22: (0.0, -6.6029575e-05, 1.9288596e-06, -7.3753189e-08, -1.7500291e-08, 3.8103247e-10, 3.3635421e-10, -2.491594e-11),
    23: (0.0, -3.4285567e-05, -1.3136864e-06, 3.3305289e-07, -1.2424349e-08, -1.3104483e-09, 1.6342681e-10, -5.9543794e-12),
}  # fmt: skip


def rows(d7, d18, d23, d25):
    """Surfaces 1 to 29: radius, thickness, (index, Abbe number)."""
    return [
        (44.62317, 1.85, (1.90366, 31.31)),  # 1
        (20.83349, 7.997, None),
        (64.27125, 2.255, (1.58313, 59.38)),
        (19.83007, 14.377, None),
        (-34.46726, 3.94, (1.497, 81.61)),  # 5
        (63.36355, 4.837, (1.84666, 23.78)),
        (-148.22321, d7, None),
        (22.9847, 3.0, (1.58313, 59.37)),
        (226.52076, 9.179, None),
        (-56.7641, 2.15, (1.58313, 59.38)),  # 10
        (-74.4917, 7.896, None),
        (INF, 1.0, None),  # 12: stop
        (26.77357, 5.498, (1.738, 32.33)),
        (-27.90173, 1.0, (2.001, 29.13)),
        (25.6278, 4.63, (1.437, 95.1)),  # 15
        (-124.48506, 0.1, None),
        (28.51624, 6.57, (1.4971, 81.56)),
        (-27.06196, d18, None),
        (31.58398, 2.467, (1.883, 40.8)),
        (11.84725, 4.371, (1.497, 81.61)),  # 20
        (25.09888, 3.547, None),
        (-38.38868, 4.787, (1.68948, 31.02)),
        (118.31093, d23, None),
        (INF, 2.57, (1.98613, 16.48)),
        (-129.57389, d25, None),  # 25
        (INF, 4.703, (1.86966, 20.02)),
        (-76.7219, 13.79, None),
        (INF, 2.85, (1.5168, 64.2)),
        (INF, 1.129, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd):
    lens = Optic("US11966030B2/example-8")
    lens.surfaces.add(index=0, thickness=INF)
    for i, (radius, thickness, glass) in enumerate(table, start=1):
        extra = {}
        if i in ASPHERES:
            conic, *terms = ASPHERES[i]
            extra = {
                "surface_type": "odd_asphere",
                "conic": conic,
                "coefficients": [0.0, 0.0, 0.0, *terms],  # starts with r^1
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
    # From surface 27, the last one with power, with the plates as thickness / index.
    out[f"bf_{position}"] = paraxial_focus(lens) + (
        sum(t / (glass[0] if glass else 1) for _, t, glass in table[26:-1])
    )
print(json.dumps(out))
