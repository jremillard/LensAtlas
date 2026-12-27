"""US12210140B2/embodiment-1: miniature camera lens, 6 elements, 3.256 mm, f/2.4. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 3.256 / 2.4
HALF_FIELD = 38.995

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.029, None),  # 1: stop
    (2.916, 0.524, (1.5352, 56.09)),
    (-4.206, 0.168, None),
    (9.422, 0.3, (1.5964, 28.48)),
    (2.246, 0.212, None),  # 5
    (5.168, 0.663, (1.5352, 56.09)),
    (-5.161, 0.189, None),
    (-1.233, 0.302, (1.6573, 20.47)),
    (-2.119, 0.097, None),
    (2.103, 0.578, (1.5402, 51.86)),  # 10
    (-14.962, 0.048, None),
    (1.046, 0.38, (1.546, 47.78)),
    (0.663, 0.357, None),
    (INF, 0.21, (1.5163, 64.14)),
    (INF, 0.64, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    2: (-2.4857, -7.0368e-02, 3.8401e-01, -5.3197e+00, 3.7235e+01, -1.6295e+02, 4.4782e+02, -7.54e+02, 7.1091e+02, -2.8746e+02),
    3: (11.76, -1.3103e-01, 3.5531e-01, -2.744e+00, 1.433e+01, -5.0018e+01, 1.1114e+02, -1.5004e+02, 1.1144e+02, -3.4651e+01),
    4: (20.205, -2.2162e-01, 4.2755e-01, -1.0316e+00, 2.256e+00, -4.7673e+00, 9.1795e+00, -1.229e+01, 9.2383e+00, -2.8525e+00),
    5: (0.11611, -2.5492e-01, 5.4414e-01, -1.7468e+00, 5.1715e+00, -1.2492e+01, 2.0664e+01, -2.1252e+01, 1.2236e+01, -2.9901e+00),
    6: (-7.1442, -1.5143e-01, 2.353e-01, -7.1215e-01, 1.562e+00, -2.6562e+00, 3.0211e+00, -2.5967e+00, 1.73e+00, -5.5113e-01),
    7: (6.7377, -3.3585e-01, 8.5343e-01, -2.2923e+00, 4.5024e+00, -6.2943e+00, 6.0582e+00, -3.9219e+00, 1.5445e+00, -2.7245e-01),
    8: (-0.0080725, -4.2507e-01, 2.6563e+00, -7.9512e+00, 1.6556e+01, -2.3788e+01, 2.2983e+01, -1.4144e+01, 4.9657e+00, -7.4801e-01),
    9: (-0.47967, -5.1978e-01, 1.8397e+00, -4.47e+00, 7.8814e+00, -9.6592e+00, 7.8862e+00, -4.0407e+00, 1.1657e+00, -1.4345e-01),
    10: (-18.054, 1.9918e-01, -4.4768e-01, 4.5881e-01, -2.3435e-01, -1.3375e-02, 7.0204e-02, -3.1264e-02, 5.7292e-03, -4.1847e-04),
    11: (18.421, 4.8652e-01, -1.1533e+00, 1.5115e+00, -1.2404e+00, 6.5014e-01, -2.1861e-01, 4.5681e-02, -5.3974e-03, 2.7561e-04),
    12: (-3.9844, -3.3382e-01, -3.7192e-02, 2.4266e-01, -1.6652e-01, 5.5004e-02, -9.7167e-03, 8.5431e-04, -2.3811e-05, -7.5544e-07),
    13: (-3.2221, -2.7125e-01, 2.0204e-01, -1.0015e-01, 3.134e-02, -5.0792e-03, 1.6729e-05, 1.4046e-04, -2.1685e-05, 1.0917e-06),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8, 5: 10, 6: 12}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle=0.0, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US12210140B2/embodiment-1")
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
    lens.fields.add(y=angle)
    lens.wavelengths.add(WAVELENGTH, is_primary=True)
    return lens


def chief_ray_height(lens):
    lens.ray_tracer.set_aiming("robust")
    try:
        return abs(value(lens.trace_generic(0, 1, 0, 0, WAVELENGTH).y))
    except ValueError:  # no chief ray found
        return np.nan


lens = build(ROWS, EPD, HALF_FIELD)
out = {"f": value(lens.paraxial.f2())}
out["ih"] = chief_ray_height(lens)
for number, front in ELEMENTS.items():
    radius, thickness, _ = ROWS[front]  # the rear surface, with air behind it
    pair = [ROWS[front - 1], (radius, thickness, None)]
    out[f"f_element{number}"] = value(build(pair, 0.1, first=front, stop=1).paraxial.f2())
print(json.dumps(out))
