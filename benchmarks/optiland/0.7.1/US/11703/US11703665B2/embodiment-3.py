"""US11703665B2/embodiment-3: wide-angle lens, 6 elements, 3.75 mm, f/1.83. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 3
EPD = 3.75 / 1.83

ROWS = [  # radius, thickness, (index, Abbe number)
    (5.3349, 0.284, (1.545, 56.1)),  # 1
    (39.4682, 0.013, None),
    (INF, 0.19, None),  # 3: stop
    (5.1701, 0.4, (1.544, 56)),
    (200.0, 0.004, None),  # 5
    (INF, 0.411, None),
    (19.2379, 0.328, (1.679, 18.4)),
    (8.7715, 0.417, None),
    (-3.5714, 1.088, (1.544, 56)),
    (-1.1415, 0.02, None),  # 10
    (3.1215, 0.378, (1.679, 18.4)),
    (1.7072, 0.622, None),
    (1.7063, 0.35, (1.566, 37.4)),
    (1.0176, 0.685, None),
    (INF, 0.21, (1.517, 64.2)),  # 15
    (INF, 0.255, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A26
    1: (7.94734, -6.9491295e-02, -6.1172048e-03, -2.3601414e-02, 4.9812817e-02, -4.0546199e-02, 2.0080739e-02, -4.2738365e-03, 0.0, 0.0, 0.0, 0.0, 0.0),
    2: (0.0, -7.1212545e-02, -6.627203e-02, 6.3193323e-01, -2.7373036e+00, 7.4164821e+00, -1.2786759e+01, 1.4049266e+01, -9.5119479e+00, 3.6138229e+00, -5.8897937e-01, 0.0, 0.0),
    4: (14.0817, -4.0543815e-02, 2.3361259e-02, 2.4967075e-02, -6.0600628e-02, 7.6022579e-02, -5.6050214e-02, 1.6843187e-02, 0.0, 0.0, 0.0, 0.0, 0.0),
    5: (-90.0, -6.8589957e-02, 2.2831071e-03, -2.0689734e-02, 9.3898308e-02, -1.960764e-01, 2.1354725e-01, -1.2123537e-01, 2.8632177e-02, 0.0, 0.0, 0.0, 0.0),
    7: (90.0, -1.5680847e-01, -5.205802e-03, -7.8843384e-02, 1.0385435e-01, -4.7531842e-02, -6.1578041e-03, 8.3272436e-03, 0.0, 0.0, 0.0, 0.0, 0.0),
    8: (37.0071, -9.5391651e-02, -7.1898861e-03, 3.017945e-03, -2.4965717e-02, 6.477581e-02, -5.9667601e-02, 2.3769423e-02, -3.5930351e-03, 0.0, 0.0, 0.0, 0.0),
    9: (-27.2943, -8.2017034e-02, 1.4410058e-01, -2.1509587e-01, 2.3072791e-01, -1.8182563e-01, 1.0626366e-01, -4.2755541e-02, 1.0139763e-02, -1.056991e-03, 0.0, 0.0, 0.0),
    10: (-2.0268, 1.4331016e-01, -3.7619118e-01, 5.3887561e-01, -5.6315148e-01, 4.2790761e-01, -2.3037007e-01, 8.4901474e-02, -2.0159516e-02, 2.7493356e-03, -1.621075e-04, 0.0, 0.0),
    11: (-37.8931, 1.8477513e-01, -2.1870383e-01, 1.6718946e-01, -1.0322334e-01, 4.8152745e-02, -1.6047179e-02, 3.718757e-03, -5.8547251e-04, 5.971335e-05, -3.5467176e-06, 9.2652326e-08, 0.0),
    12: (-16.6806, 1.5159353e-01, -1.4663145e-01, 8.3829568e-02, -3.9981522e-02, 1.5741411e-02, -4.7571464e-03, 1.0492793e-03, -1.6366942e-04, 1.7457828e-05, -1.2055812e-06, 4.8388761e-08, -8.5471792e-10),
    13: (-0.979892, -2.5812443e-01, 8.2575811e-02, 2.1911976e-02, -3.8900515e-02, 1.9438805e-02, -5.4358223e-03, 9.638624e-04, -1.1283547e-04, 8.7284413e-06, -4.3041425e-07, 1.2282501e-08, -1.5461327e-10),
    14: (-1.00936, -3.5934719e-01, 2.070565e-01, -8.8802311e-02, 2.6451053e-02, -5.4468763e-03, 7.8173165e-04, -7.8153575e-05, 5.3554471e-06, -2.4204211e-07, 6.680083e-09, -9.5457201e-11, 4.4009156e-13),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 4, 3: 7, 4: 9, 5: 11, 6: 13}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US11703665B2/embodiment-3")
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
