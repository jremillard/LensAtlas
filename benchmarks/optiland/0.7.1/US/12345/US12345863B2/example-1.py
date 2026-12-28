"""US12345863B2/example-1: wide-angle lens, 15 elements, 19.752 mm, f/1.85. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 14
EPD = 19.752 / 1.85
HALF_FIELD = 47.0

ROWS = [  # radius, thickness, (index, Abbe number)
    (95.9736, 2.2, (1.6968, 55.53)),  # 1
    (22.7534, 8.128, None),
    (44.6575, 1.55, (1.7725, 49.62)),
    (23.5501, 0.05, (1.5138, 52.97)),
    (19.532, 10.056, None),  # 5
    (-2091.0337, 1.6, (1.49782, 82.57)),
    (28.5475, 5.1, (1.95375, 32.33)),
    (62.533, 3.83333, None),
    (49.0421, 4.8, (1.804, 46.6)),
    (-423.4257, 9.69148, None),  # 10
    (62.2274, 5.0, (1.95375, 32.33)),
    (-31.1515, 1.1, (1.84666, 23.8)),
    (109.4389, 7.476, None),
    (INF, 4.522, None),  # 14: stop
    (-21.9847, 1.1, (1.6398, 34.55)),  # 15
    (180.9758, 0.2, None),
    (28.8999, 6.5, (1.49782, 82.57)),
    (-32.6652, 0.2, None),
    (40.2245, 7.6, (1.49782, 82.57)),
    (-21.1001, 1.2, (1.95375, 32.33)),  # 20
    (-133.5276, 0.2, None),
    (46.5098, 4.369, (1.963, 24.11)),
    (-174.4889, 7.98377, None),
    (-114.5192, 1.6, (1.861, 37.1)),
    (-200.0, 8.05896, None),  # 25
    (-41.2363, 2.0, (1.861, 37.1)),
    (-52.6527, 13.307079, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    5: (-1.0, 2.25913e-06, -1.46119e-09, -3.6526e-11, 7.29186e-14, -1.225e-16),
    24: (0.0, -2.36949e-05, 4.59449e-08, -2.40149e-10, 4.37008e-14, 0.0),
    25: (0.0, 1.03885e-05, -1.05283e-08, 2.5373e-10, -2.36282e-12, 5.6556e-15),
    26: (0.0, 5.70338e-05, -5.96569e-07, 1.49791e-09, -2.21943e-12, 0.0),
    27: (0.0, 6.20655e-05, -5.08156e-07, 1.34161e-09, -1.31454e-12, 0.0),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US12345863B2/example-1")
lens.surfaces.add(index=0, thickness=INF)
for i, (radius, thickness, glass) in enumerate(ROWS, start=1):
    extra = {}
    if i in ASPHERES:
        conic, *terms = ASPHERES[i]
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
        is_stop=i == STOP,
        **extra,
    )
lens.surfaces.add(index=len(ROWS) + 1)
lens.set_aperture("EPD", EPD)
lens.fields.set_type("angle")
lens.fields.add(y=0)
lens.fields.add(y=HALF_FIELD)
lens.wavelengths.add(WAVELENGTH, is_primary=True)
lens.ray_tracer.set_aiming("robust")


def paraxial_focus(lens):
    """Distance from the last surface of the table, for light parallel to the axis."""
    y, u = lens.paraxial.marginal_ray()
    return -value(y[-2]) / value(u[-2])


def chief_ray_height(lens):
    try:
        return abs(value(lens.trace_generic(0, 1, 0, 0, WAVELENGTH).y))
    except ValueError:  # no chief ray found
        return np.nan


out = {"f": value(lens.paraxial.f2())}
out["bf"] = paraxial_focus(lens)
out["ih"] = chief_ray_height(lens)
print(json.dumps(out))
