"""US9201221B2/example-1: wide-angle lens, 19 elements, 4.58 mm, f/1.9. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1  # not given in the patent
EPD = 4.58 / 1.9

ROWS = [  # radius, thickness, (index, Abbe number)
    (-39.954, 7.5, (1.491, 57.6)),  # 1: stop
    (-60.858, 3.15, None),
    (75.947, 7.0, (1.491, 57.6)),
    (30.103, 10.63, None),
    (52.508, 3.95, (1.72916, 54.7)),  # 5
    (37.163, 4.89, None),
    (39.74, 3.1, (1.618, 63.3)),
    (30.236, 11.07, None),
    (47.036, 2.2, (1.7725, 49.6)),
    (20.763, 21.6, None),  # 10
    (-57.085, 2.0, (1.84666, 23.8)),
    (23.161, 13.59, (1.72047, 34.7)),
    (-36.458, 0.2, None),
    (-40.792, 4.4, (1.6968, 55.5)),
    (20.904, 10.35, (1.8061, 33.3)),  # 15
    (879.645, 32.6, None),
    (31.113, 4.85, (1.84666, 23.8)),
    (-140.793, 0.72, None),
    (-49.049, 6.63, (1.83481, 42.7)),
    (14.754, 5.26, (1.60342, 38)),  # 20
    (311.647, 0.21, None),
    (31.325, 4.39, (1.497, 81.5)),
    (-75.721, 1.11, None),
    (-65.058, 3.59, (1.51007, 56.2)),
    (-26.267, 0.3, None),  # 25
    (71.641, 1.25, (1.83481, 42.7)),
    (18.511, 9.3, (1.497, 81.5)),
    (-20.796, 0.8, None),
    (-18.787, 1.3, (1.8, 29.8)),
    (31.726, 8.61, (1.497, 81.5)),  # 30
    (-25.497, 0.2, None),
    (67.987, 9.05, (1.497, 81.5)),
    (-28.748, 9.14, None),
    (INF, 25.0, (1.5168, 64.2)),
    (INF, 0.01, None),  # 35
]

ASPHERES = {  # surface: K, A3, A4, ... A13
    1: (-1.1123, 1.24438e-04, 1.76393e-05, -5.56037e-07, 1.9104e-09, 1.77257e-10, -2.27105e-12, -2.39691e-14, 5.39789e-16, 1.56622e-18, -8.07393e-20, 4.28499e-22),
    2: (-3.79783, 1.14607e-04, 1.4206e-05, -3.7825e-07, 7.68102e-10, 3.79499e-11, 3.06278e-13, 1.50931e-14, -3.45604e-16, -1.30153e-17, 3.22119e-19, -1.84015e-21),
    3: (-0.9999997, 3.89194e-06, 1.44302e-06, -5.5911e-08, -1.04839e-11, 1.28713e-11, -1.60829e-14, -1.76075e-15, 1.50409e-17, -1.24345e-19, 1.18328e-21, 0.0),
    4: (-1.0000001, 2.31288e-05, -3.68041e-07, -5.6211e-08, 8.3422e-11, 2.56072e-11, -2.59905e-13, -6.2872e-16, 1.00677e-17, 2.03871e-20, 1.35972e-21, 0.0),
    24: (0.0, 0.0, -2.59351e-05, 4.75779e-06, -1.42727e-07, -4.41534e-08, 7.80095e-09, -6.03164e-10, 2.00483e-11, 0.0, 0.0, 0.0),
    25: (0.0, 0.0, -1.53198e-05, 6.57667e-06, -6.85448e-07, 1.21106e-08, 5.8653e-09, -6.91668e-10, 2.48171e-11, 0.0, 0.0, 0.0),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US9201221B2/example-1")
lens.surfaces.add(index=0, thickness=INF)
for i, (radius, thickness, glass) in enumerate(ROWS, start=1):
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
# From surface 33, the last one with power, with the plates as thickness / index.
out["bf"] = paraxial_focus(lens) + (
    sum(t / (glass[0] if glass else 1) for _, t, glass in ROWS[32:-1])
)
print(json.dumps(out))
