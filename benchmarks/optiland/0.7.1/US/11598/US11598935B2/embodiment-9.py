"""US11598935B2/embodiment-9: miniature camera lens, 9 elements, 6.91 mm, f/1.88. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 6.91 / 1.88

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.694, None),  # 1: stop
    (2.825, 0.982, (1.545, 56)),
    (35.104, 0.043, None),
    (10.206, 0.34, (1.614, 26)),
    (4.483, 0.452, None),  # 5
    (13.692, 0.254, (1.656, 21.3)),
    (10.287, 0.145, None),
    (INF, 0.122, None),
    (-76.366, 0.529, (1.544, 55.9)),
    (-23.293, -0.236, None),  # 10
    (INF, 0.412, None),
    (-114.846, 0.554, (1.544, 55.9)),
    (-5.491, 0.042, None),
    (-5.976, 0.379, (1.679, 18.4)),
    (-25.137, 0.549, None),  # 15
    (5.369, 0.442, (1.705, 14)),
    (7.543, 0.52, None),
    (-64.124, 0.509, (1.607, 26.6)),
    (-5.093, 0.728, None),
    (-6.135, 0.702, (1.607, 26.6)),  # 20
    (4.217, 0.6, None),
    (INF, 0.21, (1.517, 64.2)),
    (INF, 0.221, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A24
    2: (-0.66829, 4.6187e-03, 1e-03, -6.3711e-04, 5.2868e-04, -2.2755e-04, 5.1338e-05, -5.1031e-06, 0.0, 0.0, 0.0, 0.0),
    3: (-53.676, -8.5044e-04, 4.7649e-03, -3.4534e-03, 1.4494e-03, -3.9798e-04, 6.6666e-05, -5.4549e-06, 0.0, 0.0, 0.0, 0.0),
    4: (-3.302, -7.2062e-03, 7.1572e-03, -3.2961e-03, 1.0437e-03, -1.4841e-04, 9.2252e-06, 0.0, 0.0, 0.0, 0.0, 0.0),
    5: (1.6576, -9.0811e-03, 3.5368e-03, -6.9493e-04, 2.9888e-04, -2.1194e-05, 1.8588e-05, 0.0, 0.0, 0.0, 0.0, 0.0),
    6: (-0.44309, -1.9867e-02, -1.2586e-03, 1.2019e-03, 2.1217e-04, 6.5373e-06, -1.8117e-05, 0.0, 0.0, 0.0, 0.0, 0.0),
    7: (14.816, -1.6963e-02, -1.5611e-03, 1.4545e-03, 3.3376e-04, -2.3966e-05, -1.7587e-05, 0.0, 0.0, 0.0, 0.0, 0.0),
    9: (-1.0, -6.509e-03, -2.9914e-03, 2.5937e-03, -3.2449e-03, 2.4211e-03, -9.3555e-04, 1.8684e-04, -1.4822e-05, 0.0, 0.0, 0.0),
    10: (61.52, -1.623e-02, -9.4687e-03, 1.1553e-02, -9.2638e-03, 4.5939e-03, -1.3272e-03, 2.0724e-04, -1.3256e-05, 0.0, 0.0, 0.0),
    12: (-1.0, -1.4642e-02, -1.7912e-02, 1.5078e-02, -9.3147e-03, 3.7069e-03, -8.2446e-04, 8.3966e-05, 9.8172e-08, -4.7679e-07, 0.0, 0.0),
    13: (3.9283, 3.8966e-02, -6.9411e-02, 5.3271e-02, -2.4733e-02, 7.0559e-03, -1.1892e-03, 1.0793e-04, -4.0438e-06, 0.0, 0.0, 0.0),
    14: (1.2099, 1.3503e-02, -4.1093e-02, 3.574e-02, -1.6966e-02, 4.7596e-03, -7.7971e-04, 6.9375e-05, -2.6132e-06, 0.0, 0.0, 0.0),
    15: (-1.0, -3.1508e-02, 1.0502e-02, -3.436e-03, 7.6903e-04, -9.1782e-05, -5.09e-06, 3.9018e-06, -5.066e-07, 2.0882e-08, 0.0, 0.0),
    16: (-11.057, -1.3156e-02, -1.6423e-03, 1.6633e-03, -9.2191e-04, 2.6329e-04, -4.301e-05, 3.693e-06, -1.2581e-07, 0.0, 0.0, 0.0),
    17: (-5.3785, -9.8672e-03, -5.5679e-03, 3.3124e-03, -1.2981e-03, 3.2753e-04, -5.2528e-05, 5.1529e-06, -2.7904e-07, 6.3413e-09, 0.0, 0.0),
    18: (-99.0, 1.2501e-02, -4.9453e-03, -7.4805e-04, 4.4999e-04, -6.9115e-05, 4.6713e-06, -1.3197e-07, 1.1947e-09, -1.8828e-11, 0.0, 0.0),
    19: (-1.0, 3.2535e-02, -5.2618e-03, -1.775e-03, 8.761e-04, -1.607e-04, 1.6046e-05, -9.2098e-07, 2.863e-08, -3.7436e-10, 0.0, 0.0),
    20: (-26.084, -1.458e-02, -2.6715e-03, 1.0402e-03, -1.4866e-04, 1.5796e-05, -1.4502e-06, 1.0317e-07, -5.0091e-09, 1.5219e-10, -2.59e-12, 1.8757e-14),
    21: (-1.0247, -2.3999e-02, 2.3427e-03, -1.1337e-04, -9.3825e-06, 2.266e-06, -2.0007e-07, 9.407e-09, -2.1316e-10, 4.3607e-13, 7.2483e-14, -9.8123e-16),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 9, 5: 12, 6: 14, 7: 16, 8: 18, 9: 20}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US11598935B2/embodiment-9")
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
