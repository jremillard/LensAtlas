"""US9019635B2/embodiment-1: miniature camera lens, 6 elements, 5 mm, f/2.03. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 5 / 2.03

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.372, None),  # 1: stop
    (2.101, 0.731, (1.544, 55.9)),
    (30.457, 0.078, None),
    (44.486, 0.231, (1.64, 23.3)),
    (5.294, 0.528, None),  # 5
    (-28.307, 0.9, (1.544, 55.9)),
    (-7.867, 0.489, None),
    (-1.9, 0.27, (1.64, 23.3)),
    (-2.932, 0.035, None),
    (4.657, 0.811, (1.544, 55.9)),  # 10
    (-2.472, 0.678, None),
    (-2.321, 0.402, (1.544, 55.9)),
    (4.509, 0.5, None),
    (INF, 0.3, (1.517, 64.2)),
    (INF, 0.352, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    2: (0.25779, 2.2459e-03, -2.0452e-03, 1.0162e-02, -1.4537e-02, 1.022e-02, -2.93e-03),
    3: (-1.0, -4.8538e-02, 5.4316e-02, -1.0241e-02, -2.7731e-02, 2.3082e-02, -6.2508e-03),
    4: (34.381, -1.0551e-01, 1.3912e-01, -7.4895e-02, 8.7794e-04, 1.9197e-02, -6.2225e-03),
    5: (-25.736, -4.5101e-02, 8.5513e-02, -5.0072e-02, 1.1554e-02, 4.3069e-03, -3.8226e-04),
    6: (-1.0, -6.0335e-02, -8.316e-03, -1.0175e-03, 5.1926e-03, -9.8834e-03, 4.5185e-03),
    7: (-1.0004, -3.1065e-02, -1.8047e-02, 2.1933e-03, 7.1165e-04, -3.9624e-04, 1.5021e-04),
    8: (-3.7924, 1.4155e-01, -1.8442e-01, 1.2359e-01, -5.9401e-02, 1.6688e-02, -1.8921e-03),
    9: (-0.20376, 8.1796e-02, -6.4062e-02, 3.3388e-02, -1.4873e-02, 3.8332e-03, -3.6395e-04),
    10: (-42.168, -7.5583e-02, 4.2286e-02, -1.4343e-02, 2.0688e-03, -1.0669e-04, 1.364e-06),
    11: (-4.5412, -3.0976e-02, 1.5882e-03, 8.4103e-03, -3.3817e-03, 5.2187e-04, -2.9925e-05),
    12: (-3.7804, -2.9198e-02, 7.285e-03, -7.5013e-04, 2.0121e-05, 5.539e-06, -4.7471e-07),
    13: (-2.115, -3.0744e-02, 5.2855e-03, -7.3914e-04, 6.4427e-05, -3.6881e-06, 1.0755e-07),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8, 5: 10, 6: 12}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US9019635B2/embodiment-1")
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
