"""US12287467B2/example-10: zoom lens, 16 elements, 18.56 to 193.91 mm, f/3.61 to 6.51. Optiland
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
    1: (18.56, 3.61, 0.8, 24.3834, 1.4615, 12.8907, 9.6306),
    2: (52.66, 4.94, 26.8056, 9.2359, 4.3374, 10.0148, 25.4254),
    3: (193.91, 6.51, 59.1668, 1.5288, 1.4817, 12.8705, 45.7041),
}

ASPHERES = {  # surface: K, A3, A4, ... A10
    6: (0.0, -2.8322016e-20, -9.1216737e-06, -8.4459266e-07, -7.6856168e-09, 5.6931098e-09, -4.6624148e-10, 2.9643529e-12, 6.0010706e-13),
    7: (0.0, 1.2548636e-20, 5.3135381e-06, -2.7078902e-06, 1.6553998e-07, 1.1270059e-08, -2.0009426e-09, -6.3459674e-11, 5.9635646e-12),
    11: (0.0, 0.0, 1.126801e-04, -1.7103697e-05, -4.9231461e-07, 3.4092579e-07, -1.1938411e-08, -1.7957757e-09, 1.032876e-10),
    12: (0.0, 0.0, 6.817962e-05, -1.5175526e-05, -6.3114757e-07, 3.0265139e-07, -8.0527353e-09, -1.8265257e-09, 8.7636489e-11),
    14: (0.0, 0.0, -2.4530717e-05, 4.7936127e-06, -7.9872201e-07, 1.6096956e-08, 1.1764692e-08, -5.7359066e-10, -1.2139248e-10),
    15: (0.0, -4.3368087e-20, 3.5083362e-05, 2.4796672e-06, 1.5055854e-09, 8.0278077e-09, 4.5685743e-09, -4.778568e-10, -7.6579627e-11),
    21: (0.0, 1.3877788e-18, -3.4250906e-05, -2.4015413e-05, 1.0284087e-05, -2.5037305e-06, 3.7010176e-07, -3.163636e-08, 1.1068771e-09),
    22: (0.0, 4.1633363e-18, 4.6092971e-05, -1.8484457e-05, 7.0632182e-06, -1.6952867e-06, 2.5615737e-07, -2.2616523e-08, 8.0759984e-10),
}  # fmt: skip


def rows(d5, d12, d22, d25, d29):
    """Surfaces 1 to 37: radius, thickness, (index, Abbe number)."""
    return [
        (75.16082, 1.7, (1.72825, 28.46)),  # 1
        (52.86131, 7.51, (1.4139, 100.82)),
        (1661.14885, 0.15, None),
        (67.42076, 4.465, (1.59282, 68.62)),
        (251.89285, d5, None),  # 5
        (36.92591, 1.6, (1.854, 40.38)),
        (11.13601, 6.324, None),
        (-71.72162, 0.7, (1.83481, 42.72)),
        (35.40762, 5.261, (1.80809, 22.76)),
        (-22.88396, 0.715, None),  # 10
        (-18.38455, 0.7, (1.861, 37.1)),
        (-83.67682, d12, None),
        (INF, 0.8, None),  # 13: stop
        (16.65712, 4.21, (1.58313, 59.38)),
        (-100.00351, 0.672, None),  # 15
        (33.63672, 4.757, (1.48749, 70.24)),
        (-16.86531, 0.15, None),
        (-25.60835, 0.6, (1.762, 40.1)),
        (11.48769, 3.01, (1.497, 81.54)),
        (23.10878, 2.0, None),  # 20
        (16.38349, 4.978, (1.4971, 81.56)),
        (-21.98099, d22, None),
        (475.99386, 2.0, (1.85026, 32.27)),
        (-38.8536, 0.61, (1.59522, 67.73)),
        (15.2844, d25, None),  # 25
        (-31.23122, 1.0, (1.60342, 38.03)),
        (-152.82722, 0.15, None),
        (31.65194, 3.58, (1.51823, 58.9)),
        (490.59824, d29, None),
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
    lens = Optic("US12287467B2/example-10")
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
