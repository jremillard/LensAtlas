"""US9482848B2/embodiment-4: miniature camera lens, 5 elements, 3.669 mm, f/1.8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 3.669 / 1.8
HALF_FIELD = 38.0002

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.392204, None),  # 1: stop
    (1.47246, 0.56823, (1.565, 58)),
    (4.22322, 0.2571, None),
    (-2.17607, 0.2, (1.65, 21.4)),
    (-3.74148, 0.05, None),  # 5
    (1.74843, 0.2, (1.65, 21.4)),
    (2.17049, 0.42271, None),
    (-2.96336, 0.734666, (1.565, 58)),
    (-1.07904, 0.34827, None),
    (-2.69019, 0.30993, (1.53, 55.8)),  # 10
    (2.86593, 0.5, None),
    (INF, 0.2, (1.517, 64.2)),
    (INF, 0.659092, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    2: (-0.144178, -3.09417e-03, 2.90501e-02, -6.50462e-02, 4.94657e-02, -1.40567e-03, -2.5502e-02),
    3: (-4.741471, -1.03313e-02, -5.76975e-02, 2.6574e-02, -2.74563e-02, -1.3765e-02, 1.54939e-02),
    4: (-24.808439, 1.88515e-02, 1.11508e-02, 5.11714e-02, -2.90948e-02, -3.50726e-02, 4.52172e-02),
    5: (4.480905, 1.08214e-01, 3.34387e-02, -2.20838e-02, 4.2087e-02, 3.3916e-03, -5.62364e-02),
    6: (-11.48824, -1.36116e-01, -1.08349e-01, -7.06977e-02, -3.83029e-02, 1.33994e-01, -5.05373e-02),
    7: (-1.768303, -1.37853e-01, -1.43947e-01, 1.17547e-01, -9.06723e-03, -5.38319e-02, 7.57387e-02),
    8: (1.452197, -7.42195e-02, 4.2057e-02, 2.13734e-02, 1.84734e-01, -2.64744e-01, 9.65401e-02),
    9: (-2.35283, -8.8353e-02, 1.20653e-02, -4.02883e-03, 1.28522e-03, -2.70673e-05, 3.21213e-05),
    10: (-50.0, -2.65408e-02, 6.71431e-03, -6.17951e-03, 2.07124e-03, -2.83773e-04, 1.16294e-05),
    11: (-5.052214, -2.53007e-02, 3.76908e-03, -5.44226e-04, 1.60264e-05, 3.90835e-06, -3.23128e-07),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8, 5: 10}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle=0.0, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US9482848B2/embodiment-4")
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
