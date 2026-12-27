"""US10228544B2/embodiment-1: miniature camera lens, 8 elements, 5.395 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 3
EPD = 5.395 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius, thickness, (index, Abbe number)
    (24.10442007, 3.18, (1.565, 58)),  # 1
    (5.320562553, 24.134, None),
    (INF, -1.783, None),  # 3: stop
    (13.43633803, 3.99, (1.583, 30.2)),
    (-21.01336968, 0.48, None),  # 5
    (20.93757518, 2.259, (1.565, 58)),
    (61.98504985, 0.712, None),
    (-20.77669725, 1.878, (1.661, 20.4)),
    (8.099983384, 0.234, None),
    (12.45426537, 2.551, (1.565, 58)),  # 10
    (-25.62260651, 0.05, None),
    (9.802286731, 3.772, (1.565, 58)),
    (54.30873521, 0.05, None),
    (30.35740823, 3.236, (1.514, 56.8)),
    (-79.78586782, 1.278, None),  # 15
    (-52.80596025, 0.927, (1.661, 20.4)),
    (1076.551341, 1.0, None),
    (INF, 0.2, (1.517, 64.2)),
    (INF, 3.461, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10
    2: (-0.6347312, -6.373974e-05, -3.330954e-07, -1.225711e-08, 1.01938e-10),
    4: (-0.1241374, 1.7577e-05, -7.76874e-08, -8.480514e-09, 1.014779e-10),
    5: (-3.925011, 1.645307e-04, -2.230896e-06, -9.713856e-09, 3.19431e-10),
    6: (-12.3923, -1.638014e-04, 3.137297e-06, -5.543217e-08, 4.404053e-11),
    7: (-357.6321, -5.472226e-04, 1.041401e-07, 5.418047e-09, -2.150144e-10),
    8: (4.660401, -6.45876e-05, -4.557334e-06, 1.153474e-07, -8.824977e-10),
    9: (-1.41908, -4.511984e-04, 8.036379e-06, -1.013564e-07, 9.022617e-10),
    10: (1.160063, 1.086597e-04, -5.142695e-06, 1.029807e-07, -1.163426e-09),
    11: (-1.787274, 6.054571e-04, 7.623918e-06, -1.174933e-07, 1.684909e-10),
    12: (-3.359494, -3.568053e-05, 4.57309e-07, 8.372695e-08, -5.325352e-10),
    13: (24.80422, -2.309982e-04, 1.039199e-05, -1.687118e-07, 7.972063e-10),
    14: (18.96298, 6.114576e-04, 6.870081e-06, -2.542782e-07, 3.090262e-09),
    15: (50.0, 4.127602e-05, 8.686605e-06, -1.910974e-08, 1.61876e-09),
    16: (-42.77708, -5.583548e-03, 1.94811e-04, -1.486947e-05, -6.501246e-08),
    17: (-50.0, 1.240671e-04, -4.949077e-05, 2.088854e-06, -1.438383e-08),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 4, 3: 6, 4: 8, 5: 10, 6: 12, 7: 14, 8: 16}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US10228544B2/embodiment-1")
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
