"""US12436362B2/example-6: telephoto lens, 16 elements, 484.729 mm, f/8.2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 12
EPD = 484.729 / 8.2

ROWS = [  # radius, thickness, (index, Abbe number)
    (186.86786, 1.82, (1.79952, 42.09)),  # 1
    (98.74069, 5.493, (1.80519, 25.48)),
    (695.76244, 0.5, None),
    (52.59751, 10.98, (1.43875, 94.66)),
    (-754.6738, 12.245, None),  # 5
    (82.64589, 1.39, (1.85545, 36.6)),
    (50.67734, 0.25, (1.59833, 20.31)),
    (50.02446, 4.825, None),
    (65.66566, 7.52, (1.497, 81.54)),
    (-69.44519, 1.0, (2.001, 29.13)),  # 10
    (293.09499, 29.821, None),
    (INF, 19.027, None),  # 12: stop
    (100.24336, 3.382, (1.54814, 45.83)),
    (-67.01471, 1.0, (1.80166, 44.28)),
    (-210.91109, 2.995, None),  # 15
    (-78.86283, 1.0, (2.0196, 21.45)),
    (38.02108, 1.0, None),
    (43.20132, 3.801, (1.76182, 26.61)),
    (-47.60823, 3.123, None),
    (-42.73648, 3.173, (1.8866, 34.95)),  # 20
    (-18.91263, 1.01, (1.755, 52.33)),
    (55.68201, 2.516, None),
    (38.55288, 2.614, (1.69895, 30.05)),
    (977.98366, 33.98, None),
    (42.34394, 3.353, (1.60342, 38.01)),  # 25
    (-29.366, 1.0, None),
    (-23.12774, 1.0, (1.72903, 54.04)),
    (59.14514, 76.602, None),
    (INF, 2.85, (1.5168, 64.2)),
    (INF, 0.941, None),  # 30
]

ASPHERES = {  # surface: K, A4, A5, ... A20
    8: (0.0, 7.4908539e-10, -4.2883002e-09, 6.4152608e-10, -3.7785271e-11, 1.3492319e-12, -5.5278996e-14, 4.3336242e-16, 7.2440013e-17, -1.5985966e-18, 1.176384e-19, -5.4710202e-21, -4.8645179e-23, -9.988955e-24, 3.7873529e-25, 1.6114247e-26, 1.2402294e-29, -1.8803066e-29),
    20: (0.0, 1.2810008e-06, 3.569167e-08, -2.7049482e-09, 9.4150239e-11, -5.2430482e-12, -3.4302416e-12, -4.3376566e-13, -2.2372188e-14, 2.1985279e-15, 6.4452599e-16, 5.8329039e-17, -3.7715668e-18, -3.2255058e-19, -3.1398121e-20, 4.780725e-21, -5.8115417e-22, 3.5286813e-23),
    27: (0.0, 9.7073409e-06, 2.9475306e-08, 1.0074818e-08, 4.1770659e-11, 4.2149681e-11, 8.5881506e-12, 9.3466919e-13, 5.9675232e-16, -1.6748575e-14, -2.7109599e-15, 3.4201763e-17, -3.4303968e-17, 1.2443716e-17, 1.9059487e-19, -1.1324981e-21, -1.2951123e-20, -5.6878964e-23),
    28: (0.0, 4.840256e-06, 2.0056963e-07, -7.151082e-09, 8.2083414e-11, 1.9845772e-11, -4.2077361e-12, -1.8166421e-13, 9.9391025e-14, 3.3077475e-14, 3.7207273e-15, 2.6419753e-16, -2.4109272e-17, -1.5378187e-17, 2.2441352e-19, -7.658781e-20, 4.6708343e-22, 1.2154356e-21),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US12436362B2/example-6")
lens.surfaces.add(index=0, thickness=INF)
for i, (radius, thickness, glass) in enumerate(ROWS, start=1):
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
lens.surfaces.add(index=len(ROWS) + 1)
lens.set_aperture("EPD", EPD)
lens.fields.set_type("angle")
lens.fields.add(y=0)
lens.wavelengths.add(WAVELENGTH, is_primary=True)


def paraxial_focus(lens):
    """Distance from the last surface of the table, for light parallel to the axis."""
    y, u = lens.paraxial.marginal_ray()
    return -value(y[-2]) / value(u[-2])


out = {"f": value(lens.paraxial.f2())}
# From surface 28, the last one with power, with the plates as thickness / index.
out["bf"] = paraxial_focus(lens) + (
    sum(t / (glass[0] if glass else 1) for _, t, glass in ROWS[27:-1])
)
print(json.dumps(out))
