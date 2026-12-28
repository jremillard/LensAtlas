"""US12436362B2/example-5: telephoto lens, 16 elements, 484.402 mm, f/8.2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 12
EPD = 484.402 / 8.2

ROWS = [  # radius, thickness, (index, Abbe number)
    (82.93481, 1.82, (1.6223, 53.2)),  # 1
    (62.45881, 5.589, (1.7888, 28.43)),
    (127.58828, 0.5, None),
    (50.40784, 11.608, (1.43875, 94.66)),
    (-1272.04841, 10.474, None),  # 5
    (78.62246, 5.064, (1.497, 81.54)),
    (-205.09247, 1.0, (1.744, 44.89)),
    (39.16123, 1.516, None),
    (52.28875, 7.52, (1.497, 81.54)),
    (-65.79529, 1.0, (1.95375, 32.31)),  # 10
    (946.45814, 23.315, None),
    (INF, 18.708, None),  # 12: stop
    (105.13591, 4.927, (1.61413, 40)),
    (-33.91517, 1.0, (1.88202, 37.22)),
    (-106.34532, 2.997, None),  # 15
    (-220.77327, 1.0, (2.0196, 21.45)),
    (30.37201, 1.0, None),
    (35.96465, 3.492, (1.74077, 27.76)),
    (-76.0937, 3.537, None),
    (-43.50278, 3.094, (1.861, 37.1)),  # 20
    (-18.37009, 1.01, (1.6968, 55.53)),
    (39.13997, 3.247, None),
    (46.84738, 2.684, (1.71736, 29.51)),
    (-264.95413, 40.699, None),
    (41.03167, 3.307, (1.60342, 38.01)),  # 25
    (-38.12174, 1.0, None),
    (-38.54195, 1.0, (1.72903, 54.04)),
    (40.96188, 74.338, None),
    (INF, 2.85, (1.5168, 64.2)),
    (INF, 0.868, None),  # 30
]

ASPHERES = {  # surface: K, A4, A5, ... A20
    15: (0.0, -8.4837416e-07, 2.1733055e-08, -1.5505047e-09, -4.5557389e-11, 5.6089648e-12, -4.1783212e-13, -1.856052e-14, -1.108274e-15, -6.1084997e-17, -3.2853569e-18, 5.3784727e-19, 3.2203541e-19, 6.8692585e-21, -2.5093142e-21, 3.4018058e-23, 2.5480536e-24, -8.7313483e-26),
    20: (0.0, 8.2689441e-07, -2.3422452e-07, 5.1800107e-08, -2.238761e-09, -3.2441163e-10, -5.787684e-12, 2.1059829e-12, 4.0415486e-14, 1.5254055e-14, 1.4111376e-15, 3.6699211e-18, -8.2499089e-17, 2.2339579e-18, 2.5184574e-19, 1.3991245e-20, 1.3554425e-21, -2.2765574e-22),
    27: (0.0, 4.3863034e-06, 5.2959483e-09, 4.4034342e-09, -1.0400571e-11, 2.3889832e-12, 1.0635949e-13, -5.5599539e-14, -3.9291057e-15, -4.111186e-15, 2.562718e-16, 7.0402587e-18, -1.546461e-18, -2.5992702e-18, 4.0834356e-20, 3.4539563e-21, 2.4584384e-21, 1.5515094e-22),
    28: (0.0, 3.8381302e-06, 1.4329595e-07, -1.0028179e-09, 1.4945865e-10, 6.1636813e-12, -8.4940829e-14, -5.9475038e-14, -2.4025306e-14, -3.7018085e-15, 2.8983808e-16, -1.4633059e-17, 2.0168037e-17, 5.7649725e-19, 1.68977e-19, -3.5714361e-20, -2.0027437e-22, 5.0052836e-23),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US12436362B2/example-5")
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
