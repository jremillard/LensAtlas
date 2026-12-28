"""US10935769B2/embodiment-3: miniature camera lens, 6 elements, 4.213 mm, f/1.69. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 4.213 / 1.69
HALF_FIELD = 39.4995

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.541, None),  # 1: stop
    (1.6226, 0.71, (1.5173, 95)),
    (3.6766, 0.195, None),
    (4.1274, 0.235, (1.683, 17.5)),
    (3.7343, 0.316, None),  # 5
    (11.4371, 0.33, (1.544, 56.04)),
    (40.153, 0.3, None),
    (5.7771, 0.269, (1.615, 25.96)),
    (2.8778, 0.256, None),
    (4.2636, 0.649, (1.544, 56.04)),  # 10
    (-2.2387, 0.443, None),
    (-2.9794, 0.345, (1.535, 56.11)),
    (2.4203, 0.3, None),
    (INF, 0.11, (1.5168, 64.17)),
    (INF, 0.485, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    2: (-0.35258, -5.4862e-03, 1.0196e-01, -3.8343e-01, 8.9351e-01, -1.2898e+00, 1.1647e+00, -6.4014e-01, 1.9568e-01, -2.5565e-02),
    3: (8.242, -5.0434e-02, 7.1227e-02, -5.0285e-01, 1.7549e+00, -3.6541e+00, 4.5965e+00, -3.4441e+00, 1.4153e+00, -2.4638e-01),
    4: (11.783, -9.3334e-02, 9.6001e-02, -4.8002e-01, 1.6571e+00, -3.4297e+00, 4.4179e+00, -3.4753e+00, 1.5307e+00, -2.9059e-01),
    5: (6.8479, -5.8993e-02, -6.2674e-02, 6.1839e-01, -2.4847e+00, 6.2679e+00, -9.7231e+00, 9.0648e+00, -4.6618e+00, 1.0209e+00),
    6: (-91.109, -5.6318e-02, -7.016e-02, 4.2569e-01, -2.0639e+00, 5.5127e+00, -8.9035e+00, 8.5979e+00, -4.5782e+00, 1.0349e+00),
    7: (-25.604, -5.7045e-02, -2.296e-01, 1.1412e+00, -3.2811e+00, 5.6631e+00, -6.1987e+00, 4.2183e+00, -1.633e+00, 2.7573e-01),
    8: (14.965, -2.7961e-01, 1.2308e-01, 1.3321e-01, -3.9316e-01, 3.9967e-01, -2.299e-01, 8.0476e-02, -1.7246e-02, 1.9459e-03),
    9: (-23.147, -1.7459e-01, -3.8145e-02, 2.9425e-01, -4.4351e-01, 3.7139e-01, -1.864e-01, 5.5867e-02, -9.2526e-03, 6.522e-04),
    10: (-11.385, 3.0275e-02, -1.3211e-01, 1.7735e-01, -1.5263e-01, 8.5152e-02, -3.0834e-02, 6.8666e-03, -8.4041e-04, 4.2901e-05),
    11: (-9.2618, 4.0425e-02, -2.2813e-02, 4.5557e-03, 1.0294e-02, -9.8841e-03, 3.8399e-03, -7.6903e-04, 7.8299e-05, -3.2026e-06),
    12: (-0.79298, -1.3321e-01, 6.9788e-02, -3.7922e-02, 2.6379e-02, -1.1035e-02, 2.5694e-03, -3.3714e-04, 2.3505e-05, -6.7995e-07),
    13: (-17.941, -9.6907e-02, 4.6846e-02, -1.803e-02, 4.737e-03, -7.5961e-04, 5.3508e-05, 1.7246e-06, -4.6346e-07, 1.8252e-08),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8, 5: 10, 6: 12}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle=0.0, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US10935769B2/embodiment-3")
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
