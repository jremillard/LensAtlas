"""US11740443B2/example-5: zoom lens, 33 elements, 8.297 to 1000.855 mm, f/1.76 to 5.19. Optiland
0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 36

POSITIONS = {  # focal length, F-number, d12, d23, d28, d35
    1: (8.297, 1.76, 2.399, 297.098, 2.497, 2.279),
    2: (179.363, 1.79, 162.308, 80.665, 11.964, 49.336),
    3: (1000.855, 5.19, 181.594, 2.945, 6.252, 113.482),
}

ASPHERES = {  # surface: K, A4, A5, ... A16
    13: (0.0, -2.041864e-08, 1.7997276e-07, -4.5437887e-08, 6.6751364e-09, -5.9456491e-10, 3.4600193e-11, -1.7060286e-12, 9.6566222e-14, -4.4727077e-15, 8.4045374e-17, 2.0761838e-18, -1.1818133e-19, 1.4620255e-21),
    25: (0.0, 1.6774969e-07, -8.422926e-10, -2.0469494e-12, -6.4965005e-13, 3.8125842e-15, 2.1729178e-15, 1.352817e-17, -1.6168407e-18, -1.1639852e-19, 6.8007151e-21, -1.5682732e-22, 2.2116854e-24, -1.5630382e-26),
    31: (0.0, -2.1898905e-07, -1.384413e-09, 1.2931566e-09, -2.4165943e-10, 1.8466846e-11, -6.7241617e-13, 8.4080445e-15, 1.6635466e-16, -6.6941235e-18, 1.2311712e-19, -3.5545539e-21, 7.7910896e-23, -6.2738171e-25),
}  # fmt: skip


def rows(d12, d23, d28, d35):
    """Surfaces 1 to 64: radius, thickness, (index, Abbe number)."""
    return [
        (-1247.245, 4.4, (1.83481, 42.73)),  # 1
        (378.1799, 2.0, None),
        (384.66501, 23.905, (1.43387, 95.18)),
        (-620.7148, 0.12, None),
        (607.95739, 13.672, (1.43387, 95.18)),  # 5
        (-1635.54315, 22.044, None),
        (357.64078, 18.727, (1.43387, 95.18)),
        (-2323.86403, 0.12, None),
        (333.52184, 16.884, (1.43875, 94.94)),
        (INF, 2.271, None),  # 10
        (172.83587, 16.561, (1.43875, 94.94)),
        (362.63143, d12, None),
        (435.75278, 1.862, (1.90366, 31.31)),
        (53.61935, 5.888, None),
        (-124.9, 1.8, (1.8707, 40.73)),  # 15
        (43.0723, 3.495, (1.497, 81.61)),
        (85.30127, 5.072, None),
        (-60.50976, 1.82, (1.883, 40.76)),
        (-3479.99444, 2.391, (1.94595, 17.98)),
        (-138.69469, 0.12, None),  # 20
        (217.53448, 10.316, (1.80518, 25.42)),
        (-31.70522, 1.82, (1.804, 46.53)),
        (-931.64568, d23, None),
        (197.33862, 11.635, (1.497, 81.54)),
        (-116.78713, 0.12, None),  # 25
        (338.03978, 8.59, (1.437, 95.1)),
        (-154.07793, 1.82, (1.5927, 35.31)),
        (903.60083, d28, None),
        (102.17632, 12.042, (1.437, 95.1)),
        (-357.01739, 1.488, None),  # 30
        (190.97599, 4.923, (1.437, 95.1)),
        (-1341.7305, 0.305, None),
        (183.93205, 3.502, (1.8044, 39.59)),
        (71.03957, 11.361, (1.437, 95.1)),
        (-596.98574, d35, None),  # 35
        (INF, 5.21, None),  # 36: stop
        (-179.42575, 1.8, (1.80139, 45.45)),
        (82.7466, 5.282, None),
        (49.90039, 3.622, (1.84666, 23.78)),
        (297.42629, 2.442, None),  # 40
        (-112.44053, 1.8, (1.804, 46.53)),
        (136.69219, 13.203, None),
        (-108.07011, 6.051, (1.72916, 54.09)),
        (25.68443, 8.831, (1.6398, 34.47)),
        (-54.46125, 3.071, None),  # 45
        (-46.99407, 1.988, (1.7725, 49.6)),
        (39.66945, 6.922, (1.54814, 45.78)),
        (-55.57389, 0.12, None),
        (884.41655, 2.12, (1.51742, 52.43)),
        (-144.84593, 7.934, None),  # 50
        (-97.87116, 3.03, (1.48749, 70.24)),
        (-42.84697, 4.043, None),
        (1151.08531, 1.8, (1.963, 24.11)),
        (57.15854, 7.468, None),
        (74.21323, 7.643, (1.51742, 52.43)),  # 55
        (-35.33831, 0.135, None),
        (62.39042, 6.337, (1.54072, 47.23)),
        (-44.23377, 2.258, (2.00069, 25.46)),
        (-162.17197, 0.25, None),
        (INF, 1.0, (1.51633, 64.14)),  # 60
        (INF, 11.899, None),
        (INF, 33.0, (1.60859, 46.44)),
        (INF, 13.2, (1.51633, 64.05)),
        (INF, 5.51, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd):
    lens = Optic("US11740443B2/example-5")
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
    # From surface 59, the last one with power, with the plates as thickness / index.
    out[f"bf_{position}"] = paraxial_focus(lens) + (
        sum(t / (glass[0] if glass else 1) for _, t, glass in table[58:-1])
    )
print(json.dumps(out))
