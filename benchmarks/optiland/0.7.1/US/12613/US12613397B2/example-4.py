"""US12613397B2/example-4: camera lens, 14 elements, 56.64 mm, f/1.75. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 10
EPD = 56.64 / 1.75

ROWS = [  # radius, thickness, (index, Abbe number)
    (1096.5023, 1.7, (1.51742, 52.15)),  # 1
    (52.3151, 4.8664, None),
    (62.108, 3.4305, (1.8485, 43.79)),
    (104.8268, 14.01, None),
    (48.0545, 4.197, (2.00069, 25.46)),  # 5
    (228.0475, 0.3871, None),
    (49.1446, 4.6788, (1.55032, 75.5)),
    (-3799.0336, 1.3, (1.80518, 25.46)),
    (44.939, 4.9441, None),
    (INF, 8.2989, None),  # 10: stop
    (-58.3286, 3.0277, (1.69281, 53.05)),
    (-32.6714, 0.6307, None),
    (-37.3652, 1.3, (1.5927, 35.45)),
    (21.0899, 12.7255, (1.55032, 75.5)),
    (-23.9269, 0.4305, None),  # 15
    (-23.4118, 1.22, (1.77047, 29.74)),
    (47.6054, 7.3698, (1.902, 25.26)),
    (-37.4087, 1.52, None),
    (64.2565, 8.42, (1.8707, 40.73)),
    (-49.9901, 1.42, (1.5927, 35.45)),  # 20
    (43.4897, 5.7321, None),
    (-96.9619, 1.3, (1.48749, 70.44)),
    (-2141.2354, 4.2941, None),
    (-163.3806, 2.8102, (1.68948, 31.02)),
    (INF, 17.706, None),  # 25
    (INF, 3.2, (1.5168, 64.2)),
    (INF, 1.0895, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    11: (0.0, -1.3641535e-05, -2.9546451e-08, -5.7345647e-12, 2.0363526e-12, -4.2390329e-14, 4.0499865e-16, -2.2513256e-18, 6.8244314e-21, -8.9257651e-24),
    12: (0.0, -6.2905831e-06, 6.8842459e-09, -7.235791e-10, 1.1720443e-11, -1.1915746e-13, 7.5571521e-16, -3.0142873e-18, 6.9315309e-21, -7.1626802e-24),
    24: (0.0, -3.4977238e-05, 3.8381288e-08, -2.6960417e-10, 2.7617645e-12, -1.8422371e-14, 7.6680446e-17, -1.891056e-19, 2.5195062e-22, -1.3863803e-25),
    25: (0.0, -2.9544177e-05, 9.3948338e-09, 3.1598791e-10, -3.0810672e-12, 1.8153363e-14, -6.7194254e-17, 1.5265477e-19, -1.9387623e-22, 1.0518367e-25),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US12613397B2/example-4")
lens.surfaces.add(index=0, thickness=INF)
for i, (radius, thickness, glass) in enumerate(ROWS, start=1):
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
# From surface 24, the last one with power, with the plates as thickness / index.
out["bf"] = paraxial_focus(lens) + (
    sum(t / (glass[0] if glass else 1) for _, t, glass in ROWS[23:-1])
)
print(json.dumps(out))
