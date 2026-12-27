"""US12287467B2/example-15: zoom lens, 16 elements, 18.55 to 194 mm, f/3.6 to 6.5. Optiland 0.7.1.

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
    1: (18.55, 3.6, 0.8, 23.1197, 1.1622, 12.9089, 10.9123),
    2: (52.66, 4.92, 26.7404, 8.5405, 4.0318, 10.0393, 28.1202),
    3: (194.0, 6.5, 59.5184, 1.2884, 1.1829, 12.8882, 51.2607),
}

ASPHERES = {  # surface: K, A3, A4, ... A10
    6: (0.0, 2.8322016e-20, 7.8261949e-06, -1.4711683e-06, 5.3506856e-10, 1.2770276e-08, -6.0049836e-10, -3.487344e-11, 1.8690381e-12),
    7: (0.0, 3.7645909e-20, 2.4292408e-05, -6.9408617e-06, 8.7820516e-07, -5.8638792e-09, -4.0522254e-09, -1.3872577e-10, 4.0111099e-11),
    11: (0.0, 0.0, 1.0386597e-04, -1.830384e-05, -2.6428552e-07, 3.4937098e-07, -1.3176032e-08, -1.8428614e-09, 9.3758607e-11),
    12: (0.0, 0.0, 6.8812801e-05, -1.6973597e-05, -2.8487113e-07, 3.1334042e-07, -1.0412583e-08, -1.9438813e-09, 9.4549251e-11),
    14: (0.0, 0.0, -2.8222542e-05, 4.4153722e-06, -5.6223205e-07, 1.355583e-08, 1.0084334e-08, -7.2021426e-10, -1.3370213e-10),
    15: (0.0, 2.1684043e-20, 3.9520711e-05, 3.2244678e-06, 7.1574126e-08, 2.3812894e-08, 1.7547556e-09, -5.945237e-10, -8.6586701e-11),
    21: (0.0, 2.7755576e-18, -3.5704118e-05, -2.3999694e-05, 1.0163278e-05, -2.5091538e-06, 3.7315561e-07, -3.1798051e-08, 1.0945186e-09),
    22: (0.0, -2.7755576e-18, 3.8691555e-05, -1.7858126e-05, 6.8514173e-06, -1.6999719e-06, 2.5936569e-07, -2.2696225e-08, 7.8535693e-10),
}  # fmt: skip


def rows(d5, d12, d22, d25, d29):
    """Surfaces 1 to 37: radius, thickness, (index, Abbe number)."""
    return [
        (72.7878, 1.7, (1.6896, 31.14)),  # 1
        (45.85871, 7.51, (1.497, 81.61)),
        (282.07537, 0.15, None),
        (75.28807, 4.189, (1.618, 63.33)),
        (318.49776, d5, None),  # 5
        (39.1429, 1.6, (1.80625, 40.91)),
        (11.55845, 6.733, None),
        (-54.66173, 0.71, (1.72916, 54.67)),
        (23.28159, 5.01, (1.85451, 25.15)),
        (-34.78322, 0.911, None),  # 10
        (-19.76566, 0.7, (1.854, 40.38)),
        (-98.29151, d12, None),
        (INF, 0.8, None),  # 13: stop
        (16.89668, 3.643, (1.58313, 59.38)),
        (-91.61292, 1.137, None),  # 15
        (41.74656, 4.523, (1.48749, 70.24)),
        (-16.53176, 0.15, None),
        (-30.32637, 0.6, (1.762, 40.1)),
        (11.44718, 3.043, (1.497, 81.54)),
        (24.2266, 2.0, None),  # 20
        (16.38875, 4.851, (1.4971, 81.56)),
        (-22.76096, d22, None),
        (-1108.48356, 2.0, (1.85026, 32.27)),
        (-33.01952, 0.61, (1.618, 63.33)),
        (16.6938, d25, None),  # 25
        (-27.38407, 1.0, (1.59551, 39.24)),
        (-100.59857, 0.15, None),
        (38.51542, 3.912, (1.51823, 58.9)),
        (-101.22337, d29, None),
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
    lens = Optic("US12287467B2/example-15")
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
