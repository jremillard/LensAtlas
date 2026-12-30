"""Wide-angle lens, 4 elements, 1.415 mm, f/2.2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 4
EPD = 0.643182

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    2: (-97.028, 0.38559, -0.2614, -0.33558, 1.8712, -3.639, 4.0934, -2.751, 1.0245, -0.16238),
    3: (19.847, 0.64182, 0.41625, -5.5612, 3.1555, 129.69, -640.68, 1393.0, -1474.4, 611.79),
    5: (99.0, -0.49423, 4.2453, -145.41, 2113.0, -17478.0, 80870.0, -202360.0, 242890.0, -88350.0),
    6: (-144.99, -1.0999, -2.5699, 50.012, -447.23, 2382.5, -7970.8, 16291.0, -18555.0, 8993.7),
    7: (-6.1684, -0.17737, -0.23599, 2.7783, -12.871, 30.071, -39.626, 28.9, -9.6428, 0.66919),
    8: (-1.6921, 0.92315, -3.8864, 14.357, -40.282, 76.47, -96.482, 78.349, -37.205, 7.8455),
    9: (-5.9044, -0.37717, -1.5211, 6.1613, -14.573, 19.88, -14.157, 4.3362, -0.12735, -0.092003),
    10: (-3.3673, -0.54589, 0.54574, -0.43853, 0.20077, 0.048208, -0.11707, 0.060845, -0.013921, 0.0012114),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (INF, -0.95, None),  # 1
    (-8.078, 0.434, 1.5444),
    (4.039, 0.516, None),
    (INF, 0.086, None),  # 4: stop
    (-11.829, 0.568, 1.5444),  # 5
    (-23.657, 0.085, None),
    (1.244, 0.878, 1.5444),
    (-0.816, 0.03, None),
    (1.059, 0.266, 1.67),
    (0.522, 0.381, None),  # 10
    (INF, 0.21, 1.5168),
    (INF, 0.573, None),  # 12
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd=EPD, angle=0.0, distance=INF):
    lens = Optic("US11644645B2/embodiment-5")
    lens.surfaces.add(index=0, thickness=distance)
    for i, (radius, thickness, index) in enumerate(table, start=1):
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
            material=IdealMaterial(index) if index else "air",
            is_stop=i == min(STOP, len(table)),
            **extra,
        )
    lens.surfaces.add(index=len(table) + 1)
    lens.set_aperture("EPD", epd)
    lens.fields.set_type("angle")
    lens.fields.add(y=0)
    lens.fields.add(y=angle)
    lens.wavelengths.add(WAVELENGTH, is_primary=True)
    return lens


def focal_length(lens):
    return value(lens.paraxial.f2())


def chief_ray_height(lens):
    lens.ray_tracer.set_aiming("robust")
    try:
        return abs(value(lens.trace_generic(0, 1, 0, 0, WAVELENGTH).y))
    except ValueError:  # no chief ray found
        return np.nan


out = {}
lens = build(ROWS)
out["f"] = focal_length(lens)
lens = build(ROWS, angle=57.5)
out["ih"] = chief_ray_height(lens)
print(json.dumps(out))
