"""US10620399B2/example-7: zoom lens, 23 elements, 20.24 to 117.18 mm, f/3.32. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 26

POSITIONS = {  # focal length, F-number, d15, d19, d22, d25
    1: (20.24, 3.32, 1.0, 5.98, 49.9, 14.92),
    2: (58.69, 3.32, 42.53, 6.34, 6.95, 15.98),
    3: (117.18, 3.32, 58.14, 5.9, 6.47, 1.29),
}

ASPHERES = {  # surface: K, A3, A4, ... A20
    16: (0.0, -1.4481371e-20, -2.2097151e-06, 1.1906712e-06, -2.1344004e-07, 1.2774506e-08, 1.1294113e-09, -2.328634e-10, 1.4115083e-11, 4.6903088e-13, -1.7545649e-13, 9.6716937e-15, 6.5945061e-16, -7.7270143e-17, -2.4667346e-19, 2.3248734e-19, -4.1986679e-21, -2.5896844e-22, 7.5912487e-24),
}  # fmt: skip


def rows(d15, d19, d22, d25):
    """Surfaces 1 to 43: radius, thickness, (index, Abbe number)."""
    return [
        (271.02397, 2.53, (1.772499, 49.6)),  # 1
        (53.6677, 23.14907, None),
        (-176.86065, 2.2, (1.695602, 59.05)),
        (430.29449, 0.39, None),
        (90.80833, 5.23373, (1.89286, 20.36)),  # 5
        (172.69777, 7.52493, None),
        (INF, 5.76344, (1.43875, 94.66)),
        (-157.36129, 0.12, None),
        (432.45221, 4.5763, (1.43875, 94.66)),
        (-351.96925, 11.77482, None),  # 10
        (105.41212, 2.19983, (1.84666, 23.88)),
        (57.91535, 16.99595, (1.43875, 94.66)),
        (-102.71103, 0.12, None),
        (68.91116, 6.18166, (1.695602, 59.05)),
        (251.51097, d15, None),  # 15
        (48.87312, 1.38, (1.854, 40.38)),
        (23.92316, 6.92527, None),
        (-51.61678, 1.0491, (1.63246, 63.77)),
        (37.81667, d19, None),
        (45.09991, 5.27163, (1.592701, 35.31)),  # 20
        (-57.23178, 1.05, (1.592824, 68.62)),
        (-271.05488, d22, None),
        (-42.52742, 1.05, (1.63246, 63.77)),
        (52.07641, 3.85263, (1.625882, 35.7)),
        (-137.87042, d25, None),  # 25
        (INF, 1.47098, None),  # 26: stop
        (125.78267, 3.21681, (1.9165, 31.6)),
        (-97.17131, 0.20021, None),
        (30.88167, 7.64434, (1.496999, 81.54)),
        (-44.2761, 1.10005, (1.910823, 35.25)),  # 30
        (79.59338, 5.66259, None),
        (38.09474, 6.6, (1.749497, 35.28)),
        (-103.4235, 0.99912, None),
        (128.80899, 1.10081, (1.900433, 37.37)),
        (19.22646, 10.52353, (1.63246, 63.77)),  # 35
        (-168.57645, 0.12032, None),
        (35.68369, 8.40999, (1.43875, 94.66)),
        (-24.74904, 1.88371, (1.953748, 32.32)),
        (26.58345, 18.87835, None),
        (48.89032, 4.75127, (1.720467, 34.71)),  # 40
        (-161.7717, 0.0, None),
        (INF, 2.3, (1.51633, 64.14)),
        (INF, 33.69711, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd):
    lens = Optic("US10620399B2/example-7")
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
