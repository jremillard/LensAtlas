"""US12736782B2/table-5: camera lens, 8 elements, 2.008 mm, f/2.2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
OBJECT_DISTANCE = 700.0
STOP = 9  # not given in the patent
EPD = 2.008 / 2.2

ROWS = [  # radius, thickness, (index, Abbe number)
    (12.909, 0.6, (1.5935, 67)),  # 1
    (3.571, 1.324, None),
    (9.143, 0.403, (1.5447, 55.86)),
    (1.623, 1.504, None),
    (4157.556, 0.896, (1.6393, 23.35)),  # 5
    (-3.355, 0.1, None),
    (-2.152, 0.71, (1.8042, 46.5)),
    (-3.016, 0.1, None),
    (INF, 0.101, None),  # 9: stop
    (3.594, 1.947, (1.497, 81.61)),  # 10
    (-2.099, 0.1, None),
    (-3.331, 0.4, (1.6393, 23.35)),
    (4.473, 0.169, None),
    (4.164, 2.202, (1.5447, 55.86)),
    (-2.367, 0.68, None),  # 15
    (-3.345, 0.4, (1.8697, 20.02)),
    (-5.477, 0.76, None),
    (INF, 0.2, (1.5168, 64.1983)),
    (INF, 1.605, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (0.0, 4.34329e-02, -1.09093e-02, 1.02587e-03, -3.6321e-05),
    4: (0.0, 5.78845e-02, -9.81146e-03, 1.04755e-02, -8.19866e-03),
    5: (0.0, -2.13395e-02, 1.61479e-02, -2.36362e-02, 6.46186e-03),
    6: (0.0, -2.55478e-02, 3.07277e-03, -8.5978e-03, 5.25169e-03),
    12: (0.0, -4.93431e-02, 9.95146e-03, -3.50929e-03, -2.65482e-03),
    13: (0.0, -4.72026e-02, 2.24194e-02, -5.89121e-03, 5.0064e-04),
    14: (0.0, -3.81349e-02, 7.25573e-03, -1.0466e-03, -2.66265e-05),
    15: (0.0, 1.13085e-03, 0.0, 0.0, 0.0),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 3}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, distance=INF, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US12736782B2/table-5")
    lens.surfaces.add(index=0, thickness=distance)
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


def paraxial_focus(lens):
    """Distance from the last surface of the table, for light parallel to the axis."""
    y, u = lens.paraxial.marginal_ray()
    return -value(y[-2]) / value(u[-2])


lens = build(ROWS, EPD, distance=OBJECT_DISTANCE)
out = {"f": value(lens.paraxial.f2())}
# From surface 17, the last one with power, with the plates as thickness / index.
out["bf"] = paraxial_focus(build(ROWS, EPD)) + (
    sum(t / (glass[0] if glass else 1) for _, t, glass in ROWS[16:-1])
)
for number, front in ELEMENTS.items():
    radius, thickness, _ = ROWS[front]  # the rear surface, with air behind it
    pair = [ROWS[front - 1], (radius, thickness, None)]
    out[f"f_element{number}"] = value(build(pair, 0.1, first=front, stop=1).paraxial.f2())
print(json.dumps(out))
