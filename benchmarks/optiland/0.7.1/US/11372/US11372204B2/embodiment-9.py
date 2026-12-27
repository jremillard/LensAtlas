"""US11372204B2/embodiment-9: miniature camera lens, 6 elements, 6.48 mm, f/2.48. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 6.48 / 2.48

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.672, None),  # 1: stop
    (1.537, 1.008, (1.545, 56.1)),
    (-29.304, 0.041, None),
    (-4.916, 0.22, (1.671, 19.5)),
    (-97.912, 0.227, None),  # 5
    (INF, 0.136, None),
    (-102.432, 0.273, (1.614, 26)),
    (5.665, 0.442, None),
    (38.733, 0.247, (1.671, 19.5)),
    (-42.982, 0.037, None),  # 10
    (-4.73, 0.22, (1.544, 56)),
    (-19.705, 0.065, None),
    (INF, 1.298, None),
    (-3.202, 0.692, (1.534, 55.9)),
    (-22.511, 0.3, None),  # 15
    (INF, 0.21, (1.517, 64.2)),
    (INF, 0.267, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A18
    2: (-0.29164, 4.0516e-03, 6.1634e-03, -2.8128e-03, 1.2961e-03, -7.9198e-04, 0.0, 0.0, 0.0),
    3: (83.692, 5.3215e-02, -1.8975e-02, -1.4952e-02, 1.4855e-02, -4.1133e-03, 0.0, 0.0, 0.0),
    4: (-77.102, 1.1665e-01, -3.3815e-02, 2.1519e-02, 6.6184e-03, -9.5243e-03, 0.0, 0.0, 0.0),
    5: (-90.0, 2.0745e-01, -2.1932e-01, 7.0891e-01, -1.1678e+00, 1.1659e+00, -4.5765e-01, 0.0, 0.0),
    7: (-90.0, 1.0296e-02, 1.2025e-02, 2.7302e-01, -3.7486e-01, 2.9231e-01, -8.7248e-02, 0.0, 0.0),
    8: (24.664, -8.1816e-02, 5.5107e-02, 7.3365e-02, -1.1265e-01, 3.8808e-02, 1.1824e-02, 0.0, 0.0),
    9: (90.0, -3.0347e-01, 6.9209e-01, -4.4729e+00, 1.3362e+01, -2.1487e+01, 1.7068e+01, -5.1829e+00, 0.0),
    10: (53.222, -6.2887e-01, 1.7611e+00, -4.2732e+00, 6.8632e+00, -7.8195e+00, 5.2906e+00, -1.4442e+00, 0.0),
    11: (-3.9508, -5.3393e-01, 2.0617e+00, -3.1536e+00, 8.9897e-01, 2.0998e+00, -1.9803e+00, 5.1497e-01, 0.0),
    12: (-64.547, 2.9783e-03, 4.9427e-01, -1.1798e+00, 1.2897e+00, -7.7264e-01, 2.4623e-01, -3.2922e-02, 0.0),
    14: (-13.446, -1.0046e-01, 8.0823e-02, -2.8968e-02, 1.8585e-03, 2.4678e-03, -9.3112e-04, 1.378e-04, -7.6699e-06),
    15: (-90.0, -1.2211e-01, 7.6876e-02, -3.5692e-02, 1.209e-02, -3.0336e-03, 5.1117e-04, -4.8898e-05, 1.9552e-06),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 7, 4: 9, 5: 11, 6: 14}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US11372204B2/embodiment-9")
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
