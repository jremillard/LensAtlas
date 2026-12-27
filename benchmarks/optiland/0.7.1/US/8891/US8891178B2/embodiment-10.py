"""US8891178B2/embodiment-10: miniature camera lens, 4 elements, 6.93 mm, f/2.8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial, IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 3
EPD = 6.93 / 2.8

ROWS = [  # radius, thickness, (index, Abbe number) or index
    (11.4843, 1.144, (1.571, 11.14)),  # 1
    (-13.7299, 0.85, None),
    (INF, 0.815, None),  # 3: stop
    (-0.92077, 0.35, 1.571),
    (-4.3543, 0.082, None),  # 5
    (1.29609, 2.5, 1.528),
    (-1.72597, 0.278, None),
    (-1.19023, 1.751, 1.571),
    (-2.62792, 2.0, None),
    (INF, 0.3, 1.51),  # 10
    (INF, 0.5, None),
    (INF, 0.4, 1.51),
    (INF, 2.002, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    1: (-18.4116, 1.94583e-03, -4.94882e-04, -6.53026e-05, -9.52046e-06, 0.0, 0.0),
    2: (-11.5358, 2.82324e-03, -1.6385e-03, -1.75717e-04, 3.40279e-05, 0.0, 0.0),
    4: (-5.49134, 1.52469e-02, -3.01915e-02, 2.17558e-02, -1.75123e-02, 8.80614e-03, -1.92436e-03),
    5: (-99.0, 2.50102e-02, -2.52152e-02, 3.42044e-03, 1.65285e-03, -9.21466e-04, 1.26741e-04),
    6: (-7.76685, 1.39212e-02, -7.82303e-03, 1.61177e-03, -2.93393e-04, 0.0, 0.0),
    7: (-2.10839, 2.01672e-03, 2.74231e-03, -9.33685e-04, 6.84716e-05, 0.0, 0.0),
    8: (-1.18759, 4.29527e-02, -7.22709e-03, 9.84953e-04, -4.58319e-05, 0.0, 0.0),
    9: (-1.1275, 1.01411e-02, -2.03315e-04, 1.0476e-05, -2.68873e-06, 0.0, 0.0),
}  # fmt: skip

ELEMENTS = {2: 4, 3: 6, 4: 8}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US8891178B2/embodiment-10")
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
        if isinstance(glass, tuple):
            glass = AbbeMaterial(*glass, model="buchdahl")
        elif glass:
            glass = IdealMaterial(glass)
        lens.surfaces.add(
            index=i,
            radius=radius,
            thickness=thickness,
            material=glass or "air",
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
