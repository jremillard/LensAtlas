"""US12809140B2/example-16: zoom lens, 17 elements, 17.56 to 275.65 mm, f/3.5 to 6.3. Optiland
0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 16

POSITIONS = {  # focal length, F-number, d5, d13, d21, d23, d32
    1: (17.56, 3.5, 0.6988, 32.2261, 1.6726, 11.1968, 14.1311),
    2: (59.7, 4.9, 31.7662, 13.6572, 1.7471, 4.6009, 40.2284),
    3: (275.65, 6.3, 85.9301, 0.7025, 6.89, 1.1964, 48.2115),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    22: (-5.6532648, -3.6294604e-06, -9.8079837e-08, 1.483598e-09, -3.3506078e-12, 1.5741508e-14),
    23: (-0.42619856, -1.0462914e-05, -5.6268052e-08, 1.1713784e-09, -4.5831606e-12, 2.789213e-14),
    24: (-5.4550433, -2.7568645e-07, 8.1785333e-08, -3.9221087e-10, -2.9881159e-12, 2.1535846e-14),
    25: (-5.2877656, -1.7304796e-05, 5.0303221e-08, 9.2624613e-10, -1.28146e-11, 4.544379e-14),
    26: (-2.7387464, 1.4859189e-05, -4.9937976e-08, 1.5857354e-09, -1.121145e-11, 7.834404e-15),
    27: (4.0000065, 1.9711902e-05, -9.5864134e-08, 2.6161816e-09, -2.3059296e-11, 4.6017496e-14),
}  # fmt: skip


def rows(d5, d13, d21, d23, d32):
    """Surfaces 1 to 32: radius, thickness, (index, Abbe number)."""
    return [
        (196.3394, 1.4909, (1.93967, 34.77)),  # 1
        (91.1198, 6.4369, (1.49742, 81.54)),
        (-255.3036, 0.0998, None),
        (90.3977, 4.6452, (1.54529, 74.25)),
        (1666.9525, d5, None),  # 5
        (2093.3558, 0.8602, (1.82571, 46.43)),
        (26.5938, 4.909, None),
        (-57.9315, 0.7301, (1.67733, 58.83)),
        (22.0298, 0.0998, None),
        (22.5867, 5.5135, (1.82731, 23.63)),  # 10
        (-72.6861, 0.4117, None),
        (-51.1802, 0.6934, (1.91165, 37.64)),
        (125.9832, d13, None),
        (40.7562, 2.808, (1.73166, 28.42)),
        (-74.3088, 1.5142, None),  # 15
        (INF, 4.4318, None),  # 16: stop
        (36.8499, 3.752, (1.43688, 90.76)),
        (-25.9418, 0.6449, (1.99999, 22.5)),
        (163.5947, 0.1, None),
        (27.657, 2.9492, (1.46856, 85.94)),  # 20
        (-129.2177, d21, None),
        (-50.4992, 0.6427, (1.52605, 77.18)),
        (40.1181, d23, None),
        (31.1608, 4.574, (1.48899, 82.83)),
        (-37.9586, 11.9827, None),  # 25
        (29.2121, 3.7136, (1.60775, 64.63)),
        (-323.9715, 1.197, None),
        (150.4329, 5.6455, (1.82786, 23.61)),
        (-17.1457, 0.6772, (1.93015, 35.74)),
        (220.3351, 0.9181, None),  # 30
        (-84.5417, 0.6672, (1.74086, 55.11)),
        (27.9871, d32, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd):
    lens = Optic("US12809140B2/example-16")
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
    out[f"bf_{position}"] = paraxial_focus(lens)
print(json.dumps(out))
