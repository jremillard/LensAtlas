"""US12436362B2/example-3: telephoto lens, 16 elements, 484.59 mm, f/8.2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 12
EPD = 484.59 / 8.2

ROWS = [  # radius, thickness, (index, Abbe number)
    (185.40472, 1.82, (1.6223, 53.2)),  # 1
    (88.38171, 4.873, (1.7888, 28.43)),
    (247.36545, 0.5, None),
    (57.60554, 10.406, (1.43875, 94.66)),
    (-717.49252, 20.748, None),  # 5
    (82.15348, 5.114, (1.497, 81.54)),
    (-228.56794, 1.521, (1.744, 44.89)),
    (53.20531, 1.291, None),
    (77.91077, 6.872, (1.497, 81.54)),
    (-60.71835, 1.0, (1.95375, 32.31)),  # 10
    (-854.77883, 27.236, None),
    (INF, 20.655, None),  # 12: stop
    (106.57405, 4.45, (1.61413, 40)),
    (-46.56002, 1.054, (1.88202, 37.22)),
    (-146.22834, 4.288, None),  # 15
    (-276.30542, 1.0, (2.0196, 21.45)),
    (34.26269, 1.0, None),
    (40.18616, 3.042, (1.74077, 27.76)),
    (-116.17085, 3.92, None),
    (-38.52311, 2.815, (1.861, 37.1)),  # 20
    (-18.85536, 1.01, (1.6968, 55.53)),
    (50.69666, 3.092, None),
    (54.77149, 2.749, (1.71736, 29.51)),
    (-125.45463, 48.276, None),
    (42.5556, 2.82, (1.60342, 38.01)),  # 25
    (-61.54863, 2.22, None),
    (-51.54253, 1.0, (1.72903, 54.04)),
    (49.25688, 71.387, None),
    (INF, 2.85, (1.5168, 64.2)),
    (INF, 0.901, None),  # 30
]

ASPHERES = {  # surface: K, A4, A5, ... A20
    15: (0.0, -3.2345992e-07, 6.9439008e-09, -3.1135049e-10, -1.9888944e-11, 4.7784304e-12, -3.9924872e-13, -4.4418301e-15, 5.6054145e-16, 1.7642043e-17, -8.1870147e-18, -6.3980695e-19, 1.5699176e-19, -2.1855476e-21, -1.8107084e-21, 1.6092092e-22, 6.4201372e-24, -7.0536342e-25),
    20: (0.0, 1.953386e-06, -2.5648083e-07, 5.3730694e-08, -2.1161565e-09, -3.3554772e-10, -8.1663091e-12, 1.9773921e-12, 6.1775015e-14, 2.1426992e-14, 2.1688605e-15, -9.9302668e-17, -8.1236384e-17, 2.0275038e-18, 2.2662426e-19, 9.8559176e-21, 1.7124911e-21, -2.0114648e-22),
    27: (0.0, 2.9763372e-06, 5.6517617e-08, 2.5617564e-09, 7.6114962e-11, 3.2032699e-12, 3.1166921e-14, -7.3863392e-14, -1.3241005e-14, -4.2314978e-15, 6.9757883e-17, -9.7361405e-18, 2.1567473e-19, 1.3264337e-18, 1.7181423e-19, -1.694868e-20, -1.382573e-21, 2.5691964e-22),
    28: (0.0, 3.7611326e-06, 1.0464554e-07, 1.4536482e-09, 8.6405974e-11, 4.3051044e-12, -2.5977065e-13, -1.0918522e-13, -2.724853e-14, -2.7105547e-15, 6.4447174e-16, 9.7540698e-17, -2.8614368e-18, -4.0260645e-19, -8.879265e-20, -8.1283858e-21, 3.1410459e-22, 4.6201497e-22),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US12436362B2/example-3")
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
