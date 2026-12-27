"""US11294156B2/embodiment-1: zoom lens, 24 elements, 5.18 to 90.04 mm, f/1.86 to 3. Optiland
0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 30

POSITIONS = {  # focal length, F-number, d15, d17, d24, d27, d29
    1: (5.18, 1.86, 0.79, 8.2, 42.29, 12.29, 1.6),
    2: (21.04, 1.86, 34.35, 5.03, 5.04, 17.57, 3.18),
    3: (90.04, 3.0, 48.73, 5.28, 2.91, 2.11, 6.14),
}

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (0.0, 8.50691e-07, 7.67858e-10, -1.87256e-12, 2.04087e-15, -1.18869e-18, 3.5221e-22, -4.16301e-26),
    8: (0.0, 8.51072e-07, -1.26425e-11, -5.09277e-13, 1.0725e-15, -1.67422e-18, 1.3102e-21, -4.00302e-25),
    28: (-17.4464, 1.47451e-06, -5.06636e-09, 5.1098e-12, 0.0, 0.0, 0.0, 0.0),
}  # fmt: skip


def rows(d15, d17, d24, d27, d29):
    """Surfaces 1 to 46: radius, thickness, (index, Abbe number)."""
    return [
        (212.531, 2.7, (1.83481, 42.7)),  # 1
        (35.761, 26.69, None),
        (-96.759, 2.0, (1.8515, 40.8)),
        (-309.137, 0.15, None),
        (101.288, 4.82, (1.89286, 20.4)),  # 5
        (256.658, 1.29, None),
        (133.986, 10.12, (1.59522, 67.7)),
        (-125.696, 6.94, None),
        (292.988, 1.8, (1.8, 29.8)),
        (48.201, 13.26, (1.43875, 94.7)),  # 10
        (-229.927, 0.4, None),
        (109.122, 13.41, (1.43387, 95.1)),
        (-70.421, 0.4, None),
        (83.897, 6.87, (1.76385, 48.5)),
        (-5495.256, d15, None),  # 15
        (129.99, 0.7, (2.001, 29.1)),
        (17.771, d17, None),
        (-360.451, 0.8, (1.59522, 67.7)),
        (33.329, 2.94, None),
        (-79.064, 5.51, (1.85478, 24.8)),  # 20
        (-12.457, 0.7, (1.883, 40.8)),
        (244.291, 0.2, None),
        (40.072, 2.9, (1.64769, 33.8)),
        (-142.975, d24, None),
        (-32.347, 0.8, (1.72916, 54.7)),  # 25
        (58.424, 2.31, (1.84666, 23.8)),
        (-907.159, d27, None),
        (72.504, 6.54, (1.58313, 59.4)),
        (-46.466, d29, None),
        (INF, 1.37, None),  # 30: stop
        (172.455, 5.61, (1.51742, 52.4)),
        (-38.794, 1.0, (1.8515, 40.8)),
        (-109.873, 35.5, None),
        (61.347, 4.51, (1.64769, 33.8)),
        (-80.388, 0.5, None),  # 35
        (129.44, 0.9, (1.883, 40.8)),
        (22.619, 4.9, (1.497, 81.5)),
        (128.053, 0.2, None),
        (56.837, 6.77, (1.497, 81.5)),
        (-25.586, 0.9, (2.001, 29.1)),  # 40
        (-106.423, 0.7, None),
        (160.219, 4.87, (1.48749, 70.2)),
        (-35.055, 4.0, None),
        (INF, 33.0, (1.60859, 46.4)),
        (INF, 13.2, (1.5168, 64.2)),  # 45
        (INF, 7.45, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd):
    lens = Optic("US11294156B2/embodiment-1")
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
    # From surface 43, the last one with power, with the plates as thickness / index.
    out[f"bf_{position}"] = paraxial_focus(lens) + (
        sum(t / (glass[0] if glass else 1) for _, t, glass in table[42:-1])
    )
print(json.dumps(out))
