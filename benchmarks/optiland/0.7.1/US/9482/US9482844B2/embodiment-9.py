"""US9482844B2/embodiment-9: miniature camera lens, 5 elements, 3.1 mm, f/2.4. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 3
EPD = 3.1 / 2.4

ROWS = [  # radius, thickness, (index, Abbe number)
    (1.264, 0.447, (1.542, 62.9)),  # 1
    (-46.969, -0.002, None),
    (INF, 0.081, None),  # 3: stop
    (6.215, 0.24, (1.639, 23.5)),
    (1.877, 0.28, None),  # 5
    (4.603, 0.26, (1.65, 21.5)),
    (4.175, 0.17, None),
    (-3.448, 0.518, (1.544, 55.9)),
    (-1.008, 0.307, None),
    (-122.932, 0.328, (1.535, 55.7)),  # 10
    (1.168, 0.5, None),
    (INF, 0.21, (1.517, 64.2)),
    (INF, 0.261, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (-3.8075, 1.7611e-01, -2.0161e-01, 6.7898e-03, -3.3441e-01, 3.9061e-01, -2.8069e-01, 0.0),
    2: (-94.348, -3.1147e-01, 9.0059e-01, -1.8436e+00, 1.6676e+00, -2.0304e-01, -7.18e-01, 0.0),
    4: (-99.0, -2.8079e-01, 1.6954e+00, -2.6553e+00, 2.4578e+00, -2.1237e+00, 2.79e+00, 0.0),
    5: (-13.576, 1.8589e-02, 1.1949e+00, -2.9934e+00, 8.8668e+00, -1.7892e+01, 1.6463e+01, 0.0),
    6: (-99.0, -3.7944e-01, 1.0348e-01, 1.229e-01, 8.4576e-02, 1.2476e+00, -2.4544e+00, 0.0),
    7: (-73.564, -2.6295e-01, 2.0798e-02, 2.4777e-01, -2.7695e-03, 1.2937e-01, -3.2236e-01, 0.0),
    8: (-2.9247, -3.8621e-02, 1.9426e-01, -9.2634e-01, 3.2468e+00, -4.9098e+00, 3.4521e+00, -9.6229e-01),
    9: (-4.2687, -2.7734e-01, 6.1601e-01, -1.2493e+00, 2.0264e+00, -1.682e+00, 6.6274e-01, -1.0081e-01),
    10: (-99.0, -5.3295e-01, 5.5581e-01, -6.2157e-01, 4.9592e-01, -2.095e-01, 4.463e-02, -4.0987e-03),
    11: (-8.0733, -2.7405e-01, 2.0488e-01, -1.3603e-01, 5.4579e-02, -1.1766e-02, 9.9947e-04, -7.4416e-06),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 4, 3: 6, 4: 8, 5: 10}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US9482844B2/embodiment-9")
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


def paraxial_focus(lens):
    """Distance from the last surface of the table, for light parallel to the axis."""
    y, u = lens.paraxial.marginal_ray()
    return -value(y[-2]) / value(u[-2])


lens = build(ROWS, EPD)
out = {"f": value(lens.paraxial.f2())}
# From surface 11, the last one with power, with the plates as thickness / index.
out["bf"] = paraxial_focus(lens) + (
    sum(t / (glass[0] if glass else 1) for _, t, glass in ROWS[10:-1])
)
for number, front in ELEMENTS.items():
    radius, thickness, _ = ROWS[front]  # the rear surface, with air behind it
    pair = [ROWS[front - 1], (radius, thickness, None)]
    out[f"f_element{number}"] = value(build(pair, 0.1, first=front, stop=1).paraxial.f2())
print(json.dumps(out))
