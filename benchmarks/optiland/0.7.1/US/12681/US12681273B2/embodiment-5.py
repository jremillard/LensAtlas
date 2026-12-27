"""US12681273B2/embodiment-5: wide-angle lens, 8 elements, 2.06 mm, f/2.25. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 8
EPD = 2.06 / 2.25

ROWS = [  # radius, thickness, (index, Abbe number)
    (7.8099, 0.65, (1.804, 46.6)),  # 1
    (1.8527, 1.392, None),
    (13.8381, 0.671, (1.671, 19.5)),
    (13.7383, 0.35, None),
    (INF, 0.052, None),  # 5
    (-5.7824, 1.149, (1.614, 25.7)),
    (-4.3049, 0.644, None),
    (INF, 0.286, None),  # 8: stop
    (-12.6232, 1.366, (1.723, 38)),
    (-3.0934, 0.221, None),  # 10
    (INF, 0.0, None),
    (6.6382, 2.333, (1.545, 56)),
    (-1.5407, 0.031, (1.485, 53.2)),
    (-1.619, 1.285, (1.671, 19.5)),
    (-15.2137, 0.0, None),  # 15
    (INF, 1.102, None),
    (5.0352, 1.185, (1.545, 56)),
    (-760.0501, 0.107, None),
    (INF, 0.4, (1.517, 64.2)),
    (INF, 1.115, None),  # 20
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (1.21212, 1.500986e-02, -4.102331e-03, 4.737352e-04, -2.790737e-05, 8.189336e-07, -9.158727e-09, 0.0),
    2: (-0.15237, 1.552766e-02, 1.16825e-03, -2.871699e-03, 6.335214e-04, -1.972568e-04, 2.660905e-05, 0.0),
    3: (-56.7082, 3.893301e-02, 6.322213e-03, -1.011289e-02, 3.785569e-03, -1.617124e-03, 4.369854e-04, -4.273714e-05),
    4: (48.7834, 7.643038e-02, -3.650322e-03, 1.734066e-02, -3.845637e-02, 3.198956e-02, -1.308751e-02, 2.078797e-03),
    6: (-4.4705, 4.833771e-02, -2.167101e-02, 3.855104e-02, -4.259372e-02, 3.105876e-02, -1.23198e-02, 1.936465e-03),
    7: (1.12791, 2.583125e-02, -2.593098e-03, -4.470207e-03, 1.50441e-02, -1.504411e-02, 6.666021e-03, -1.087167e-03),
    9: (69.2245, 1.462188e-02, -4.332622e-03, 2.144187e-04, 7.379386e-05, -1.392082e-17, 0.0, 0.0),
    10: (0.194082, 4.050357e-03, -9.132396e-03, 5.294756e-03, -1.813971e-03, 2.18966e-04, 0.0, 0.0),
    12: (-9.86134, 6.457013e-03, -1.224961e-02, 8.991644e-03, -4.175381e-03, 1.293376e-03, -2.460369e-04, 2.083186e-05),
    13: (-0.605329, 1.894817e-01, -5.20034e-01, 6.563034e-01, -4.411619e-01, 1.626323e-01, -3.090988e-02, 2.364127e-03),
    14: (-0.508199, 4.005488e-02, -1.504638e-01, 2.19416e-01, -1.530073e-01, 5.634461e-02, -1.058509e-02, 8.019337e-04),
    15: (13.7176, -1.854291e-02, 7.050948e-03, -1.103185e-04, -6.422899e-04, 1.833524e-04, -2.100204e-05, 9.144892e-07),
    17: (-38.0974, 1.95985e-02, -2.642451e-02, 1.090829e-02, -2.355352e-03, 2.804973e-04, -1.737326e-05, 4.377443e-07),
    18: (-90.0, 4.182943e-02, -2.628401e-02, 7.766598e-03, -1.289732e-03, 1.21038e-04, -5.990905e-06, 1.214805e-07),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 3, 3: 6, 4: 9, 5: 12, 7: 14, 8: 17}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US12681273B2/embodiment-5")
    lens.surfaces.add(index=0, thickness=INF)
    for i, (radius, thickness, glass) in enumerate(table, start=1):
        extra = {}
        number = first + i - 1  # in the lens
        if number in ASPHERES:
            conic, *terms = ASPHERES[number]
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
            is_stop=i == stop,
            **extra,
        )
    lens.surfaces.add(index=len(table) + 1)
    lens.set_aperture("EPD", epd)
    lens.fields.set_type("angle")
    lens.fields.add(y=0)
    lens.wavelengths.add(WAVELENGTH, is_primary=True)
    return lens


lens = build(ROWS, EPD)
out = {"f": value(lens.paraxial.f2())}
for number, front in ELEMENTS.items():
    radius, thickness, _ = ROWS[front]  # the rear surface, with air behind it
    pair = [ROWS[front - 1], (radius, thickness, None)]
    out[f"f_element{number}"] = value(build(pair, 0.1, first=front, stop=1).paraxial.f2())
print(json.dumps(out))
