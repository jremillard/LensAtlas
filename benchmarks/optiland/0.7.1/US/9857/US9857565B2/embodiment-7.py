"""US9857565B2/embodiment-7: camera lens, 7 elements, 3.492 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 7
EPD = 3.492 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius, thickness, (index, Abbe number)
    (32.6527873, 1.218, (1.487, 70.44)),  # 1
    (6.44226073, 4.129, None),
    (-38.77791062, 1.289, (1.497, 81.61)),
    (4.045973521, 7.074, None),
    (5.734141092, 1.889, (1.497, 81.61)),  # 5
    (-13.26040653, -0.306, None),
    (INF, 0.356, None),  # 7: stop
    (14.25869603, 2.558, (1.565, 58)),
    (-9.910868769, 1.584, None),
    (-53.60190288, 0.331, (2.003, 19.32)),  # 10
    (7.900163926, 1.38, None),
    (524.2904599, 1.669, (1.497, 81.61)),
    (-6.940390056, 1.915, None),
    (8.980311108, 3.178, (1.497, 81.61)),
    (29.33961205, 1.0, None),  # 15
    (INF, 0.3, (1.517, 64.2)),
    (INF, 0.442, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10
    8: (9.963978, -9.870321e-04, -9.40908e-06, 1.789373e-06, -2.006256e-07),
    9: (-24.87857, -6.903493e-04, 3.295341e-04, -2.02369e-05, 1.206645e-06),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 3, 3: 5, 4: 8, 5: 10, 6: 12, 7: 14}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US9857565B2/embodiment-7")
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
