"""US10739556B2/example-6: telephoto lens, 15 elements, 242.517 mm, f/4.12. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 15
EPD = 242.517 / 4.12

ROWS = [  # radius, thickness, (index, Abbe number)
    (438.58008, 4.342, (1.48749, 70.24)),  # 1
    (-438.58008, 0.25, None),
    (107.32089, 8.322, (1.497, 81.54)),
    (-279.53618, 1.95, (1.6516, 58.62)),
    (275.04981, 5.997, None),  # 5
    (50.56998, 2.204, (1.51742, 52.43)),
    (35.05153, 10.112, (1.497, 81.54)),
    (90.51726, 8.827, None),
    (58.28612, 4.202, (1.90366, 31.31)),
    (118.42, 2.97, (1.8061, 40.93)),  # 10
    (35.26634, 14.99, None),
    (42.39364, 2.31, (1.56732, 42.82)),
    (29.63183, 7.04, (1.43875, 94.66)),
    (429.4761, 8.568, None),
    (INF, 4.335, None),  # 15: stop
    (357.12638, 1.025, (1.76521, 32.85)),
    (55.83052, 3.031, None),
    (-70.85488, 2.878, (1.70945, 56.03)),
    (104.88455, 7.611, None),
    (139.85427, 2.666, (1.95034, 27.48)),  # 20
    (75.47311, 7.642, (1.70975, 29.51)),
    (-116.78453, 21.988, None),
    (109.49943, 5.704, (1.57996, 40.35)),
    (-82.49903, 11.53, None),
    (-65.44503, 2.406, (2.00001, 27.82)),  # 25
    (-129.77188, 68.816, None),
    (INF, 3.2, (1.5168, 64.2)),
    (INF, 0.023, None),
]

ASPHERES = {  # surface: K, A3, A4, ... A17
    16: (3.2641687, -2.4157292e-07, -1.8845838e-07, 1.9756598e-09, 6.4542287e-11, 4.0955448e-14, -8.1675328e-14, -7.4024136e-15, -9.1764222e-16, -1.1834289e-16, -9.905716e-18, -1.1112985e-18, -1.1228893e-20, 1.4664311e-21, 3.4413852e-23, -5.2515832e-24),
    17: (-0.01461694, -3.4281116e-07, -8.5297902e-07, -1.0996087e-08, -1.2575554e-13, 4.6204547e-12, -5.7013968e-14, -2.6331635e-14, -2.8473312e-15, -1.8498833e-16, -1.045024e-17, -2.4798929e-18, -4.3326607e-20, -5.1172447e-21, 3.4049552e-22, 2.3364426e-23),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US10739556B2/example-6")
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
# From surface 26, the last one with power, with the plates as thickness / index.
out["bf"] = paraxial_focus(lens) + (
    sum(t / (glass[0] if glass else 1) for _, t, glass in ROWS[25:-1])
)
print(json.dumps(out))
