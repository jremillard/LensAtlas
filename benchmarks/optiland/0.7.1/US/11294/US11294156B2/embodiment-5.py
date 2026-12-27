"""US11294156B2/embodiment-5: zoom lens, 28 elements, 4.65 to 70 mm, f/1.86 to 3.25. Optiland
0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 38

POSITIONS = {  # focal length, F-number, d21, d23, d32, d35, d37
    1: (4.65, 1.86, 1.0, 1.63, 41.8, 16.65, 11.57),
    2: (18.03, 1.86, 6.52, 36.14, 4.73, 20.86, 4.4),
    3: (70.0, 3.25, 8.06, 50.55, 3.13, 2.1, 8.8),
}

ASPHERES = {  # surface: K, A3, A4, ... A16
    1: (0.0, 2.00416e-05, 2.01908e-06, -3.54513e-07, 4.23993e-08, -2.25048e-09, 6.53476e-11, -1.52261e-12, 7.31332e-14, -3.86937e-15, 1.17047e-16, -1.68068e-18, 3.35077e-21, 1.81568e-22, -1.48782e-24),
    3: (0.0, -1.9279e-05, -3.50109e-07, 2.58082e-07, -4.86051e-08, 6.50104e-09, -6.3072e-10, 4.26422e-11, -2.00734e-12, 5.97297e-14, -6.05939e-16, -3.04509e-17, 1.42606e-18, -2.49033e-20, 1.65847e-22),
    10: (0.0, -4.57624e-06, 1.17993e-06, -4.47262e-08, 1.2193e-08, -2.0804e-09, 2.05982e-10, -1.08908e-11, 1.92256e-13, 6.37488e-15, -7.38032e-17, -2.66989e-17, 1.42896e-18, -3.00141e-20, 2.37468e-22),
    36: (-4.09012, 0.0, -2.80012e-06, 0.0, 7.91996e-10, 0.0, -6.3445e-13, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
}  # fmt: skip


def rows(d21, d23, d32, d35, d37):
    """Surfaces 1 to 54: radius, thickness, (index, Abbe number)."""
    return [
        (381.375, 2.5, (1.83481, 42.7)),  # 1
        (32.515, 16.52, None),
        (112.526, 2.0, (1.83481, 42.7)),
        (67.517, 12.14, None),
        (-95.754, 1.75, (1.8919, 37.1)),  # 5
        (-416.656, 0.15, None),
        (91.721, 4.32, (1.95906, 17.5)),
        (263.393, 4.84, None),
        (197.012, 8.18, (1.59522, 67.7)),
        (-103.635, 4.89, None),  # 10
        (-180.228, 5.69, (1.43387, 95.1)),
        (-65.497, 1.26, None),
        (-54.143, 1.7, (1.7552, 27.5)),
        (-94.831, 0.18, None),
        (170.296, 1.7, (1.9165, 31.6)),  # 15
        (59.538, 15.93, (1.43875, 94.7)),
        (-77.142, 0.4, None),
        (-588.801, 7.27, (1.43387, 95.1)),
        (-73.827, 0.4, None),
        (109.341, 5.85, (1.76385, 48.5)),  # 20
        (-3274.403, d21, None),
        (-478.512, 5.28, (1.59522, 67.7)),
        (-135.386, d23, None),
        (112.166, 0.7, (2.001, 29.1)),
        (17.077, 4.58, None),  # 25
        (-33.336, 0.7, (1.43875, 94.7)),
        (1254.88, 1.32, None),
        (3966.226, 5.61, (1.85478, 24.8)),
        (-15.229, 0.65, (1.883, 40.8)),
        (118.389, 0.21, None),  # 30
        (36.534, 2.77, (1.64769, 33.8)),
        (-1030.026, d32, None),
        (-34.322, 0.75, (1.72916, 54.7)),
        (64.399, 2.27, (1.84666, 23.8)),
        (-561.529, d35, None),  # 35
        (87.493, 6.73, (1.58913, 61.1)),
        (-44.947, d37, None),
        (INF, 1.0, None),  # 38: stop
        (77.471, 5.53, (1.51742, 52.4)),
        (-58.107, 1.0, (1.83481, 42.7)),  # 40
        (868.968, 35.5, None),
        (52.707, 5.33, (1.6398, 34.5)),
        (-63.588, 0.96, None),
        (-758.337, 0.85, (1.883, 40.8)),
        (23.797, 5.06, (1.48749, 70.2)),  # 45
        (323.412, 0.2, None),
        (57.907, 7.6, (1.43875, 94.7)),
        (-22.073, 0.85, (2.001, 29.1)),
        (-59.606, 0.13, None),
        (168.855, 5.13, (1.48749, 70.2)),  # 50
        (-32.559, 4.0, None),
        (INF, 33.0, (1.60859, 46.4)),
        (INF, 13.2, (1.5168, 64.2)),
        (INF, 7.45, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd):
    lens = Optic("US11294156B2/embodiment-5")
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
    # From surface 51, the last one with power, with the plates as thickness / index.
    out[f"bf_{position}"] = paraxial_focus(lens) + (
        sum(t / (glass[0] if glass else 1) for _, t, glass in table[50:-1])
    )
print(json.dumps(out))
