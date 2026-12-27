"""US9746643B2/embodiment-3: miniature camera lens, 5 elements, 4.683 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 4.683 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.517, None),  # 1: stop
    (2.566209311, 0.543, (1.565, 58)),
    (7.248293317, 1.054, None),
    (-8.098724094, 0.989, (1.565, 58)),
    (-5.448609954, 0.433, None),  # 5
    (-1.389451489, 0.618, (1.65, 21.4)),
    (-1.690393677, 0.05, None),
    (7.364239171, 1.332, (1.565, 58)),
    (-1.20965837, 0.05, None),
    (9.732752744, 0.396, (1.583, 30.2)),  # 10
    (0.913492312, 0.7, None),
    (INF, 0.2, (1.517, 64.13)),
    (INF, 0.981, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    2: (-0.2047317, 8.350923e-03, 3.546306e-03, -2.081995e-03, 2.673453e-03, -1.175099e-03, 2.530313e-04),
    3: (4.976194, 6.349848e-03, -3.631254e-03, 6.230267e-03, -4.332645e-03, 1.651672e-03, -2.432573e-04),
    4: (16.28504, -3.4908e-02, 4.748019e-03, -1.222625e-02, 3.745389e-03, 4.951494e-04, -8.546436e-04),
    5: (2.916522, -4.21846e-02, -7.185741e-04, -7.210672e-04, -2.84738e-03, 1.083082e-03, -8.900342e-05),
    6: (-0.4301318, 5.430834e-03, 1.721578e-02, -7.284993e-03, 5.949785e-04, 3.737567e-04, 2.39669e-05),
    7: (-0.7389748, 1.317501e-02, 1.540447e-04, 6.35641e-04, -1.23901e-04, -1.643699e-05, 4.496746e-06),
    8: (5.370615, 2.372978e-04, -3.997454e-04, 4.18978e-05, 6.180707e-06, -2.407855e-06, -9.85155e-09),
    9: (-8.910096, 3.116258e-03, 4.988984e-04, 4.890759e-05, 1.817068e-05, -3.928346e-06, 1.084529e-07),
    10: (-50.0, -1.962551e-02, 6.795314e-04, -9.492932e-07, 3.563757e-06, 4.354574e-06, -4.27747e-07),
    11: (-5.616003, -1.366378e-02, 8.067958e-04, -5.750768e-05, -1.228612e-06, 7.217204e-07, -3.851781e-08),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8, 5: 10}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US9746643B2/embodiment-3")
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
